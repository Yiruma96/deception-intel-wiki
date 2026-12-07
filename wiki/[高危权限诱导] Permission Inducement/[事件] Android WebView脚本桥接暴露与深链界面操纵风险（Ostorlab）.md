# [事件] Android WebView脚本桥接暴露与深链界面操纵风险（Ostorlab）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2/A5 WebView 脚本桥接暴露与深链界面劫持  
> **漏洞/事件标识**：`Ostorlab — Android WebView Bridge Exposure` ｜ **公开日期**：2026-01-07 ｜ **采集批次**：`Hop 229A`（`v9.1.5`）

## 1. 核心机制与权限边界绕过分析
Ostorlab 分析 Android 应用中暴露的 WebView 脚本桥接接口与深链处理链组合风险：若应用未限制 WebView 加载域名白名单即挂载原生桥接接口，外部恶意链接可进入受信任应用容器内调用原生能力或实施界面欺骗。

## 2. 界面诱骗与交互利用面（§0）
借可信品牌 App 的内置浏览器容器加载外部受控页面，复用宿主信任背书进行钓鱼交互或界面操纵。

## 3. 端侧行为序列
1. 攻击者通过外部链接或深链触发目标应用启动内置 WebView 并加载非预期页面。
2. 页面利用容器内暴露的脚本桥接接口访问宿主原生能力或本地状态。
3. 在受信任宿主界面上下文中实施社工诱导或越权操作。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 依托知名品牌 App 的合法深链拉起内置页面，消除用户对外部钓鱼域名的警觉。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 严格限制 WebView 可信源白名单，最小化暴露原生脚本桥接方法并校验调用来源。 |
| **HSDR（端侧检测响应）** | 监控外部深链拉起 WebView 后加载非白名单域名并触发高危原生桥接调用的行为。 |
| **page-tagger（界面识别）** | 检测宿主 WebView 内嵌页面出现异常账号索取、权限引导或仿冒系统弹窗特征。 |
| **3B Agent（端侧智能体）** | 当外部深链诱导内置 WebView 访问未知域并请求原生敏感接口时，及时告警并阻断桥接调用。 |

## 6. 一手来源与溯源证据
- [Ostorlab (2026-01-07) — Android WebView addJavascriptInterface Bridge Exposure](https://blog.ostorlab.co/ai-pentest-android-webview-bridge-exposure.html)
