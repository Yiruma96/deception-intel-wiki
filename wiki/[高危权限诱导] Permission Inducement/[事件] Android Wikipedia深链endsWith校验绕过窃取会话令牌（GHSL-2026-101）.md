# [事件] Android Wikipedia深链endsWith校验绕过窃取会话令牌（GHSL-2026-101）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2/A5 深链域名校验绕过劫持 WebView 会话  
> **漏洞/事件标识**：`CVE-2026-65993` ｜ **公开日期**：2026-10-01 ｜ **采集批次**：`Hop 222A`（`v8.8.0`）

## 1. 核心机制与权限边界绕过分析
Wikipedia for Android 的 `MainActivity.handleIntent()` 在处理可浏览深链 `wikipedia://` 时，仅使用 `String.endsWith("wikipedia.org")` 校验主机名而未验证点号边界或精确匹配，导致 `evil-wikipedia.org` 或 `notwikipedia.org` 等伪造域名直接通过校验并由 `PageActivity` 加载，进而窃取用户会话令牌与账号权限。

## 2. 界面诱骗与交互利用面（§0）
通过短信、聊天或网页投放 `wikipedia://evil-wikipedia.org/...` 伪装百科词条深链，点击后直接拉起正版 Wikipedia App 展示攻击者页面，用户毫无跳转外部浏览器警觉。

## 3. 端侧行为序列
1. 攻击者通过钓鱼网页或社交消息诱导用户点击 `wikipedia://evil-wikipedia.org/...` 深链。
2. `MainActivity.handleIntent()` 的 `endsWith("wikipedia.org")` 校验被后缀碰撞域名绕过。
3. 正版 Wikipedia App 内直接加载攻击者页面并外传会话令牌或诱导二次登录。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> “点击在官方百科 App 中查看完整词条验证信息。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 将深链主机校验替换为精确域名匹配或带前导点号（`.wikipedia.org`）的规范化主机校验。 |
| **HSDR（端侧检测响应）** | 监控官方 App 通过自定义 Scheme 深链拉起后请求非官方根域名的异常外联行为。 |
| **page-tagger（界面识别）** | 识别包含 `evil-*` 等后缀碰撞域名的自定义 Scheme 深链跳转卡片。 |
| **3B Agent（端侧智能体）** | 检测到 `BROWSABLE` 深链将官方 App 导向非官方域名并伴随 Cookie 读取时，立即拦截并警示。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2026-101 — CVE-2026-65993 (Malicious Deep Links Can Steal Wikipedia Android Session Cookies)](https://securitylab.github.com/advisories/GHSL-2026-101_apps-android-wikipedia/)
