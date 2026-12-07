# [事件] Apple官方Core Graphics TCC授权触发三联原语（CGRequestScreenCaptureAccess / CGRequestListenEventAccess / CGRequestPostEventAccess）：macOS录屏、击键监听与键鼠注入API指纹

- **追踪批次**：`Hop-156B`
- **涉及地区**：全球
- **披露/更新时间**：2026-06
- **§0 准入自检**：Apple开发者官方文档Core Graphics Functions与CGRequestScreenCaptureAccess()明确了macOS 10.15+程序化检测与拉起三大最高危TCC权限弹窗的核心API——屏幕录制（ScreenCaptureAccess）、全局输入监控（ListenEventAccess）与合成事件注入控屏（PostEventAccess），构成端侧静态符号审计与动态TCC诱权拦截的精准指纹。

## 1. 机制与诱骗面综述

综合Apple Developer官方《Core Graphics Functions》与《CGRequestScreenCaptureAccess()》规范：macOS通过三组对称的Preflight预检与Request请求API精准门控三大最高危交互级TCC权限——CGPreflightScreenCaptureAccess()/CGRequestScreenCaptureAccess()（触发屏幕录制授权）、CGPreflightListenEventAccess()/CGRequestListenEventAccess()（触发输入监控/全局键盘击键捕获授权）以及CGPreflightPostEventAccess()/CGRequestPostEventAccess()（触发辅助功能/合成键鼠事件注入授权）。在macOS远控木马、假会议软件与窃密加载器逆向与端侧检测中，凡非专业录屏/远控/辅具类新装二进制同时导入这三组Core Graphics符号并轮询Preflight驱动全屏图文引导弹窗，即可近乎零误报地锁定为高危TCC三联诱权木马。

## 2. 端侧四阶段交互链

1. 伪装为远程面试、在线协作或效率工具的macOS恶意二进制启动后，循环调用CGPreflightScreenCaptureAccess()、CGPreflightListenEventAccess()与CGPreflightPostEventAccess()探测当前TCC授权态 → 2. 若返回false，恶意程序依次调用对应CGRequest* API拉起系统TCC提示并叠加内置分步高亮引导窗，催促用户在“系统设置 > 隐私与安全性”逐一勾选放行 → 3. 一旦三项全部返回true，恶意程序即刻同时具备实时窥屏、全局键盘记录与远程模拟键鼠控屏转账的完全接管能力 → 4. 端侧SG与HSDR可直接将“非白名单二进制同时导入上述三联Core Graphics符号 + 循环轮询Preflight强弹引导页”作为M1类TCC诱骗的核心检测指纹

## 3. 核心要点提炼

> Core Graphics三联原语CGRequestScreenCaptureAccess、CGRequestListenEventAccess与CGRequestPostEventAccess精准对应macOS录屏、击键监听与合成控屏三大最高危TCC诱导入口。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在Mach-O静态扫描中对同时引用ScreenCaptureAccess、ListenEventAccess与PostEventAccess符号的非白名单应用直接标高危，HSDR需拦截其循环轮询Preflight强逼授权的行为。

## 5. 一手验证来源

- [Core Graphics Functions | Apple Developer Documentation](https://developer.apple.com/documentation/coregraphics/core-graphics-functions)
- [CGRequestScreenCaptureAccess() | Apple Developer Documentation](https://developer.apple.com/documentation/coregraphics/cgrequestscreencaptureaccess())
