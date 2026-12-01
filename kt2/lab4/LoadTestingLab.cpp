#include <algorithm>
#include <atomic>
#include <chrono>
#include <iomanip>
#include <iostream>
#include <mutex>
#include <numeric>
#include <random>
#include <string>
#include <thread>
#include <vector>

using namespace std::chrono;

// --- 1. Эмуляция целевого сервиса (БД / внешнее API) ---
bool simulate_network_request() {
    thread_local std::mt19937 rng(std::random_device{}());
    std::uniform_int_distribution<int> delay_dist(10, 50);

    int delay_ms = delay_dist(rng);
    std::this_thread::sleep_for(milliseconds(delay_ms));

    // Имитация вероятности серверной ошибки HTTP 500
    return delay_dist(rng) > 12;
}

// --- 2. Глобальные счетчики и синхронизация ---
std::atomic<int> successful_requests(0);
std::atomic<int> failed_requests(0);
std::mutex latencies_mutex;
std::vector<double> latencies;

// --- 3. Виртуальный пользователь (поток-воркер) ---
void load_worker(int requests_per_thread) {
    std::vector<double> thread_latencies;
    thread_latencies.reserve(requests_per_thread);

    for (int i = 0; i < requests_per_thread; ++i) {
        auto t0 = high_resolution_clock::now();
        bool ok = simulate_network_request();
        auto t1 = high_resolution_clock::now();

        duration<double, std::milli> elapsed = t1 - t0;
        thread_latencies.push_back(elapsed.count());

        if (ok) {
            ++successful_requests;
        } else {
            ++failed_requests;
        }
    }

    std::lock_guard<std::mutex> guard(latencies_mutex);
    latencies.insert(latencies.end(), thread_latencies.begin(), thread_latencies.end());
}

// --- 4. Вспомогательная функция вычисления перцентиля ---
double compute_percentile(const std::vector<double>& sorted_data, double ratio) {
    if (sorted_data.empty()) {
        return 0.0;
    }
    size_t idx = static_cast<size_t>(sorted_data.size() * ratio);
    if (idx >= sorted_data.size()) {
        idx = sorted_data.size() - 1;
    }
    return sorted_data[idx];
}

// --- 5. Выполнение одного нагрузочного сценария ---
void execute_scenario(const std::string& title,
                      int num_threads,
                      int requests_per_thread,
                      int ramp_up_delay_ms) {
    successful_requests.store(0);
    failed_requests.store(0);
    latencies.clear();

    const int planned_requests = num_threads * requests_per_thread;
    latencies.reserve(planned_requests);

    std::cout << "==========================================================\n";
    std::cout << "Scenario: " << title << "\n";
    std::cout << "Threads: " << num_threads
              << " | Req/Thread: " << requests_per_thread
              << " | Planned: " << planned_requests
              << " | Ramp-up: " << ramp_up_delay_ms << " ms\n";
    std::cout << "----------------------------------------------------------\n";

    auto start_ts = high_resolution_clock::now();

    std::vector<std::thread> workers;
    workers.reserve(num_threads);
    for (int i = 0; i < num_threads; ++i) {
        workers.emplace_back(load_worker, requests_per_thread);
        if (ramp_up_delay_ms > 0) {
            std::this_thread::sleep_for(milliseconds(ramp_up_delay_ms));
        }
    }

    for (auto& w : workers) {
        w.join();
    }

    auto end_ts = high_resolution_clock::now();
    duration<double> total_sec = end_ts - start_ts;

    std::sort(latencies.begin(), latencies.end());

    double min_ms = latencies.front();
    double max_ms = latencies.back();
    double avg_ms =
        std::accumulate(latencies.begin(), latencies.end(), 0.0) / latencies.size();
    double p95_ms = compute_percentile(latencies, 0.95);
    double p99_ms = compute_percentile(latencies, 0.99);
    double tps = successful_requests.load() / total_sec.count();
    double err_pct = (100.0 * failed_requests.load()) / planned_requests;

    std::cout << std::fixed << std::setprecision(2);
    std::cout << "Execution Time:      " << total_sec.count() << " sec\n";
    std::cout << "Successful Requests: " << successful_requests.load() << "\n";
    std::cout << "Failed Requests:     " << failed_requests.load()
              << " (" << err_pct << "%)\n";
    std::cout << "Throughput (TPS):    " << tps << " req/sec\n";
    std::cout << "Latency Min / Avg:   " << min_ms << " ms / " << avg_ms << " ms\n";
    std::cout << "Latency P95 / P99:   " << p95_ms << " ms / " << p99_ms << " ms\n";
    std::cout << "Latency Max:         " << max_ms << " ms\n\n";
}

// --- 6. Точка входа: прогон всех сценариев исследования ---
int main() {
#ifdef NDEBUG
    std::cout << "Build Mode: RELEASE (C++14)\n\n";
#else
    std::cout << "Build Mode: DEBUG (C++14)\n\n";
#endif

    // 1. Базовый тест: 50 потоков, мгновенный старт
    execute_scenario("Baseline (50 threads)", 50, 20, 0);

    // 2. Проверка масштабируемости: 500 потоков, мгновенный старт
    execute_scenario("Scalability (500 threads)", 500, 20, 0);

    // 3. Ступенчатый разгон нагрузки (Ramp-up 100 мс): 50 потоков
    execute_scenario("Ramp-up (50 threads, step 100 ms)", 50, 20, 100);

    return 0;
}
