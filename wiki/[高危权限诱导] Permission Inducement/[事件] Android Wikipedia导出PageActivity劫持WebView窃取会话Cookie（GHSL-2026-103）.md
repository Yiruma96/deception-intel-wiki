# [事件] Android Wikipedia导出PageActivity劫持WebView窃取会话Cookie（GHSL-2026-103）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2/A5 导出 Activity 劫持 WebView 窃取会话  
> **漏洞/事件标识**：`CVE-2026-65994` ｜ **公开日期**：2026-10-01 ｜ **采集批次**：`Hop 221A`（`v8.7.5`）

## 1. 核心机制与权限边界绕过分析
Wikimedia Android 应用（`apps-android-wikipedia`）导出的 `PageActivity` 仅凭域名首段匹配 `thankyou` 且携带 `order_id` 与 `wmf_campaign=Android` 参数即放行外部 URL，将其直接送入启用 JavaScript 并通过 `SharedPreferenceCookieManager` 注入会话 Cookie 的 `SingleWebViewActivity`（且 `OkHttpWebViewClient` 附加 `Access-Control-Allow-Origin: *`），使本地恶意应用可加载任意钓鱼页并外传账号信息。

## 2. 界面诱骗与交互利用面（§0）
用户在真实 Wikipedia App 内部 WebView 中看到攻击者托管的钓鱼或凭据验证页面，毫无第三方浏览器跳转迹象，极易信任并交出凭据，同时页面脚本已静默窃取登录态与邮箱。

## 3. 端侧行为序列
1. 本地恶意应用构造 `https://thankyou.attacker.com/phish?order_id=1&wmf_campaign=Android` 显式 Intent 发往 `org.wikipedia.page.PageActivity`。
2. `PageActivity` 域名首段校验被 `thankyou` 子域绕过，拉起特权 `SingleWebViewActivity` 并自动附加用户会话 Cookie。
3. 恶意页面在合法 App WebView 内执行 JS 请求用户敏感接口并通过 `navigator.sendBeacon` 静默外传，或展示同源风格登录钓鱼框。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 在官方 App 内嵌 WebView 中展示高度可信的伪造提示：“捐赠/账号安全校验已完成，请确认您的账号信息以继续。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 严格校验完整注册域名白名单（拒绝仅匹配首段子域），禁止对非官方域注入 `SharedPreferenceCookieManager` 会话凭证与通配 CORS 头。 |
| **HSDR（端侧检测响应）** | 监测知名官方 App 内嵌 WebView 意外加载非白名单域并伴随 `sendBeacon` 敏感接口数据外发。 |
| **page-tagger（界面识别）** | 当原生 App WebView 内出现要求重新输入账号密码或异常外域证书的表单页时，高亮警示域名背离。 |
| **3B Agent（端侧智能体）** | 发现第三方本地应用通过显式 Intent 驱动其他 App 打开外部域 WebView 且伴随凭证读取，立即拦截页面加载。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2026-103 — CVE-2026-65994 (Local Apps Can Hijack Wikipedia Android WebViews and Steal Session Cookies)](https://securitylab.github.com/advisories/GHSL-2026-103_apps-android-wikipedia/)
