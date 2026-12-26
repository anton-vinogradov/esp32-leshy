#include <cassert>
#include <cstdint>
#include <iostream>
#include "apps/self_test/WifiTestNetwork.h"
#include "apps/self_test/SelfTestController.h"
#include "ui/CapturePrivacy.h"
using namespace leshy1::apps::self_test;

namespace {
using namespace leshy1::ui::visual;

struct TestDisplay {
    int reads = 0;
    void readRect(int x, int y, int width, int height, std::uint16_t* out) {
        assert(x == 0 && width == Layout::ScreenWidth && height == 1);
        ++reads;
        for (int i = 0; i < width; ++i) out[i] = static_cast<std::uint16_t>(y + 1);
    }
};

void checkCaptureRows(std::int16_t top, std::int16_t height) {
    TestDisplay display;
    CapturePrivacy privacy;
    std::array<std::uint16_t, Layout::ScreenWidth> row{};
    privacy.protect(top, height);
    for (int y = top - 1; y <= top + height; ++y) {
        row.fill(0xffff);
        privacy.readRow(display, y, row);
        const int expected = y == top - 1 || y == top + height ? y + 1 : 0;
        for (auto pixel : row) assert(pixel == expected);
    }
    assert(display.reads == 2);
    privacy.clear();
    privacy.readRow(display, top, row);
    for (auto pixel : row) assert(pixel == top + 1);
}
}  // namespace

int main() {
    checkCaptureRows(74, 19);  // Test network.
    checkCaptureRows(72, 28);  // Web companion.
    checkCaptureRows(88, 42);  // PIN editor.
    WifiTestNetwork network;
    assert(!network.running() && !network.due(100));
    assert(!network.begin(100, false, true));
    assert(!network.begin(100, true, false));
    assert(network.begin(100, true, true));
    assert(network.remainingSeconds(100) == 60);
    assert(!network.begin(59999, true, true)); // No renewal.
    assert(!network.due(60099) && network.due(60100));
    assert(network.remainingSeconds(60100) == 0);
    network.stop(WifiTestNetwork::StopReason::Deadline);
    assert(!network.running());
    assert(network.begin(UINT32_MAX - 50U, true, true));
    assert(!network.due(10));
    assert(network.due(60000));
    network.stop(WifiTestNetwork::StopReason::User);
    network.stop(WifiTestNetwork::StopReason::User);
    SelfTestController menu;
    assert(menu.nextMode() && menu.nextMode() && !menu.nextMode());
    assert(menu.selectedMode() == SelfTestMode::WifiNetwork);
    assert(menu.activate({}, 1));
    assert(menu.view() == SelfTestView::WifiNetwork);
    assert(!menu.hasReport() && !menu.runAwaitingFinish());
    assert(!menu.report().readOnly);
    assert(!menu.activate({}, 2));
    assert(menu.back() && menu.view() == SelfTestView::ModeMenu);
    assert(menu.selection() == 2);
    std::cout << "Wi-Fi product test network: admission, deadline, no renewal, menu-only entry passed\n";
}
