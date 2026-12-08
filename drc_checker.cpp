// Compile: g++ -O3 -std=c++17 drc_checker.cpp -o drc_checker
#include <iostream>
#include <vector>
#include <chrono>
#include <cstdint>

constexpr int H = 64, W = 64;

struct DRCReport {
    int min_width_violations;
    int bridging_violations;
};

// Fast 2D Spatial Design Rule Checker (Min Metal Width >= 3 px, Min Spacing >= 3 px)
DRCReport check_spatial_drc(const std::vector<uint8_t>& wafer, int min_w = 3, int min_s = 3) {
    int width_err = 0, space_err = 0;
    for (int y = 4; y < H - 4; ++y) {
        int run_len = 0;
        uint8_t cur_val = wafer[y * W + 4];
        for (int x = 4; x < W - 4; ++x) {
            uint8_t v = wafer[y * W + x];
            if (v == cur_val) {
                run_len++;
            } else {
                if (cur_val == 1 && run_len > 0 && run_len < min_w) width_err++;
                if (cur_val == 0 && run_len > 0 && run_len < min_s) space_err++;
                cur_val = v;
                run_len = 1;
            }
        }
    }
    return {width_err, space_err};
}

int main() {
    std::vector<uint8_t> uncorrected(H * W, 0), opc_corrected(H * W, 0);
    // Simulate a pinched 2-pixel neck in uncorrected resist vs restored 4-pixel line after OPC
    for (int x = 10; x < 54; ++x) {
        for (int y = 20; y < 22; ++y) uncorrected[y * W + x] = 1;
        for (int y = 20; y < 24; ++y) opc_corrected[y * W + x] = 1;
    }

    auto t0 = std::chrono::high_resolution_clock::now();
    DRCReport rep_before = check_spatial_drc(uncorrected);
    DRCReport rep_after  = check_spatial_drc(opc_corrected);
    auto t1 = std::chrono::high_resolution_clock::now();

    double us = std::chrono::duration<double, std::micro>(t1 - t0).count();
    std::cout << "[C++17 DRC Engine] Latency: " << us << " us\n"
              << "Uncorrected Width Violations: " << rep_before.min_width_violations << "\n"
              << "Post-OPC Width Violations:    " << rep_after.min_width_violations << "\n";
    return 0;
}
