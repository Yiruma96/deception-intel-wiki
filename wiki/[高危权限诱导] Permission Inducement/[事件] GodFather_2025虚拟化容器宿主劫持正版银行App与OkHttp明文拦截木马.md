# [事件] GodFather 2025 虚拟化容器宿主劫持正版银行 App 与 OkHttp 明文拦截木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 全球近 500 款金融应用（美、英、加、德、西、法、意银行及 100+ 加密钱包），虚拟化沙箱主攻 12 家土耳其银行
* **涉事软件与样本**：`GodFather` 2025 虚拟化版（伪装合法音乐应用、虚拟化宿主进程 `com.heb.reb:va_core`、基于 VirtualApp/Xposed 框架）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 钓鱼站下发经 ZIP 结构篡改的假音乐应用 APK，利用 Session 安装器绕过 Android 受限设置并弹出全功能授权弹窗。 | **【全功能权限诱导与土耳其语假更新遮罩原话】**<br>权限弹窗：「You need to grant permission to use all the features of the application」<br>`sunblack` 遮罩：「Güncelleme kuruluyor..」 |
| **2. 诱导进入/下载** | 诱导开启无障碍与通知权限后，解析本机已安装的正版银行 APK，在自身虚拟化容器（VirtualApp）内克隆部署正版银行沙箱副本。 | — |
| **3. 端内强迫交互** | 拦截用户点击正版银行图标的 Intent 并重定向至虚拟 `StubActivity`（用户操作的是**货真价实的正版银行 UI**，毫无假网页破绽），后台直接 Hook `OkHttpClient.Builder.build()` 窃取明文账密并 Hook `getEnabledAccessibilityServiceList` 返回空列表逃避银行反欺诈风控。 | — |
| **4. 盗刷/收割** | 弹出锁屏覆盖层窃取 PIN/图案后，经 WebSocket 下发手势注入与黑屏假更新遮罩完成账户接管。 | — |

### 汇聚信源与样本
* [Zimperium zLabs: Your Mobile App, Their Playground — The Dark Side of Virtualization in GodFather (2025-06)](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)
