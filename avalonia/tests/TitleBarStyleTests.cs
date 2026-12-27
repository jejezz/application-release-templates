// From jejezz/application-release-templates avalonia/ (conventions/title-bar.md)
using Avalonia.Controls;
using Avalonia.Headless.XUnit;
using Avalonia.Media;
using __APP_NAMESPACE__.Platform;

namespace __APP_NAMESPACE__.Tests;

/// <summary>제목 표시줄의 색 계산. OS가 그리는 제목 표시줄 자체는 헤드리스에 없다 — 실제 창으로 확인한다.</summary>
public sealed class TitleBarStyleTests
{
    static Window Sample() => new()
    {
        Resources =
        {
            ["AppSurface"] = new SolidColorBrush(Colors.Navy),
            ["AppTextHi"] = new SolidColorBrush(Colors.White),
            ["AppTextMid"] = new SolidColorBrush(Colors.Silver),
        },
    };

    [AvaloniaFact]
    public void 면의_색은_활성_상태와_무관하고_글자색만_바뀐다()
    {
        var w = Sample();
        Assert.Equal((Colors.Navy, Colors.White), TitleBarStyle.ColorsFor(w, "AppSurface", active: true));
        Assert.Equal((Colors.Navy, Colors.Silver), TitleBarStyle.ColorsFor(w, "AppSurface", active: false));
    }

    [AvaloniaFact]
    public void 없는_색이면_OS_기본색으로_둔다() => Assert.Null(TitleBarStyle.ColorsFor(Sample(), "NoSuchColor", active: true));

    [AvaloniaFact]
    public void 색을_Windows의_순서로_바꾼다() => Assert.Equal(0x00332211u, TitleBarStyle.ToColorRef(Color.FromRgb(0x11, 0x22, 0x33)));
}
