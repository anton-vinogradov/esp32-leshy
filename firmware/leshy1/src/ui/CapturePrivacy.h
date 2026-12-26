#pragma once

#include <array>
#include <cstdint>

#include "ui/VisualTheme.h"

namespace leshy1::ui::visual {

// The display can still hold a secret after the session ends. Keep the
// protected rows until the renderer overwrites them, even during navigation.
class CapturePrivacy final {
public:
    void protect(std::int16_t top, std::int16_t height) {
        first_ = top;
        end_ = static_cast<std::int16_t>(top + height);
    }

    void clear() { first_ = end_ = 0; }

    template <typename Display>
    void readRow(Display& display, std::int32_t y,
                 std::array<std::uint16_t, Layout::ScreenWidth>& pixels) const {
        if (y >= first_ && y < end_) {
            pixels.fill(0);
            return;
        }
        display.readRect(0, y, Layout::ScreenWidth, 1, pixels.data());
    }

private:
    std::int16_t first_ = 0;
    std::int16_t end_ = 0;
};

}  // namespace leshy1::ui::visual
