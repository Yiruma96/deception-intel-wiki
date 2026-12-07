# [事件] Android Home Assistant导出MyActivity劫持WebView调用getExternalAuth窃取令牌（GHSL-2023-142）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2/A5 导出 Activity WebView 任意 JS 与原生鉴权接口窃密  
> **漏洞/事件标识**：`CVE-2023-41898` ｜ **公开日期**：2024-01-30 ｜ **采集批次**：`Hop 222A`（`v8.8.0`）

## 1. 核心机制与权限边界绕过分析
Home Assistant Companion for Android（`<= 2023.6.0`）导出的 `MyActivity` 允许加载外部 URL 并通过 `homeassistant://navigate/` 重定向至启用 JavaScript 且注入 `JavascriptInterface` 的 `WebViewActivity`，且 `entityId:` 路径参数未经净化直接拼接进 `WebView.evaluateJavascript`，使攻击者可调用原生 `externalApp.getExternalAuth` 接口直接窃取智能家居访问令牌（`access_token`）。

## 2. 界面诱骗与交互利用面（§0）
诱导用户点击智能家居控制链接或本地恶意应用触发 `MyActivity`，在正版 Home Assistant 界面内无感执行注入脚本窃取长期控制令牌。

## 3. 端侧行为序列
1. 攻击者通过钓鱼网页或本地应用向导出的 `MyActivity` 发送恶意导航链接。
2. 重定向触发 `homeassistant://navigate/entityId:...` 闭合原脚本字符串并注入 `externalApp.getExternalAuth` 调用。
3. 在无额外用户授权确认下窃取智能家居 `access_token`，实现对门锁/摄像头等物联网设备的远程接管。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> “您的智能家居自动化场景已更新，点击立即在 Home Assistant 中同步查看。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止将未验证外部 Intent 参数拼接进 `evaluateJavascript`，并对暴露敏感凭据的 `JavascriptInterface` 严格限制可信源。 |
| **HSDR（端侧检测响应）** | 监测智能家居控制 App 内嵌 WebView 加载非绑定本地服务器域名并调用原生鉴权桥接接口。 |
| **page-tagger（界面识别）** | 对伪装智能家居场景同步、携带异常 `homeassistant://navigate/` 载荷的网页跳转页进行风险提示。 |
| **3B Agent（端侧智能体）** | 发现 WebView 导航参数触发 `getExternalAuth` 且存在外部域名回传时，立即阻断并提示重置令牌。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2023-142 — CVE-2023-41898 (Arbitrary URL Loading in WebView in Home Assistant Android Companion)](https://securitylab.github.com/advisories/GHSL-2023-142_Home_Assistant_Companion_for_Android/)
