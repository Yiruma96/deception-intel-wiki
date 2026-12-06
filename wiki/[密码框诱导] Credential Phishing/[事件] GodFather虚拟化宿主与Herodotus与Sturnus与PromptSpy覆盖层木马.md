# [事件] GodFather 虚拟化宿主 / Herodotus / Sturnus / PromptSpy / Klopatra 覆盖层木马

* **攻击类型**：密码框诱导（虚拟化劫持 / 仿人输入覆盖层 / GenAI 解析 UI）
* **活跃时间与地区**：2025–2026 · 欧洲、拉美及全球
* **涉事软件与样本**：已下载剖析 **3 份 GodFather**（`com.motivities.grubroot` 空应用名、`com.parcellize.unmatrimonial`、`com.sulphatase.wordman`）、**1 份 Sturnus**（`com.uvxuthoq.noscjahae`，`0cf970d2ee94`）、**2 份 Hook**（`Ultraviewer`、`Sicurezza APP`）；**Herodotus**（`com.cd3.app`）、**PromptSpy / VNCSpy**、**Klopatra**（Virbox 加壳）、**Bazuka**（截屏桌面/锁屏作覆盖层）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 伪装安全组件/工具侧载** | 仿冒安全模块（`Banca Sicura`、`Sicurezza APP`）、远控工具（`Ultraviewer`）或盗版 IPTV 侧载并诱导开启无障碍权限 | **【伪装安全校验 / 取消扣费】**<br>CyberDakait 集群以「取消信用卡保护计划免扣费」诱导安装；12321 曝光国内仿冒银行称「账户异常触发风控，逾期冻结」 |
| **2. 覆盖层或虚拟化宿主拦截凭据** | 监听目标银行启动后弹出动态 HTML 覆盖层，或如 GodFather 在宿主虚拟化框架内直接运行真实银行 App 副本拦截全部输入；Bazuka 截屏桌面/锁屏作为伪装遮罩 | — |
| **3. 仿人延时输入与 AI 防清理** | Herodotus 引入拟人随机击键延时对抗银行行为风控；PromptSpy 实时调用 Gemini 解析屏幕 UI 并将自身锁定在多任务列表防清理；Sturnus 同步读取 WhatsApp/Telegram/Signal 解密明文 | — |







### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_GodFather_HiByMusic_7xLRM_ViberA11y_3bbef6f3|[sample] Android_GodFather_HiByMusic_7xLRM_ViberA11y_3bbef6f3（GodFather银行木马仿海贝音乐com.hiby.music：7枚U+200E零宽字符混淆DEHA Müzik+AOSP泄露密钥+伪Viber无障碍+虚拟屏覆盖全套原语）]]（`sha256:3bbef6f36e2e` · 本地实样已落盘）

| 家族 / 实测包名 | SHA-256 | 静态逆向提取的高危权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `GodFather` / `com.alphainventor.filemanager` + `com.motivities.grubroot` | `75cc07a1af57d9d2...` | 逐字插入 9 个 `U+200E` LRM 方向符混淆 + 空标签 `Ayarlar` + 冒充 `com.viber.voip.InputService` + `TYPE_ACCESSIBILITY_OVERLAY` 绕过悬浮窗权限 | [查看完整逆向](./samples/%5Bsample%5D%20GodFather_com.alphainventor.filemanager_75cc07a1.md) |
| `GodFather` / `com.motivities.grubroot` | `a6ed100ae42e4fda...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20GodFather_com.motivities.grubroot_a6ed100a.md) |
| `GodFather` / `com.parcellize.unmatrimonial` | `c2bccfc8b3bdf2da...` | 高危权限: `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20GodFather_com.parcellize.unmatrimonial_c2bccfc8.md) |
| `GodFather` / `com.snaperfect.inframe1` | `3d4f63fc88ec8a4d...` | 高危权限: `BIND_ACCESSIBILITY_SERVICE`, `CALL_PHONE`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS` | [查看完整逆向](./samples/%5Bsample%5D%20GodFather_com.snaperfect.inframe1_3d4f63fc.md) |
| `GodFather` / `com.sulphatase.wordman` | `58d335b2fd86126a...` | 高危权限: `QUERY_ALL_PACKAGES`, `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20GodFather_com.sulphatase.wordman_58d335b2.md) |
| `Hook` / `com.gayiwefahilumo.zufi` | `4f181b3a42657a4c...` | 高危权限: `CALL_PHONE`, `CAMERA`, `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_CONTACTS` | [查看完整逆向](./samples/%5Bsample%5D%20Hook_com.gayiwefahilumo.zufi_4f181b3a.md) |
| `Hook` / `com.half.powder` | `6ca691c97ab0028c...` | 高危权限: `REQUEST_INSTALL_PACKAGES` | [查看完整逆向](./samples/%5Bsample%5D%20Hook_com.half.powder_6ca691c9.md) |
| `Hook` / `p31e2586d.p0e6e1473.pca88ca83` | `2b332adf4e52168c...` | 高危权限: `FOREGROUND_SERVICE`, `QUERY_ALL_PACKAGES`, `READ_SMS`, `RECEIVE_SMS`, `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` | [查看完整逆向](./samples/%5Bsample%5D%20Hook_p31e2586d.p0e6e1473.pca88ca83_2b332adf.md) |

### 汇聚信源与样本
* [Zimperium: GodFather Virtualization Dark Side (2025-06-18)](https://zimperium.com/blog/your-mobile-app-their-playground-the-dark-side-of-the-virtualization)
* [ThreatFabric: Herodotus Mimics Human Behaviour (2025-10-28)](https://www.threatfabric.com/blogs/new-android-malware-herodotus-mimics-human-behaviour-to-evade-detection)
* [ThreatFabric: Sturnus Bypassing E2EE Messengers (2025-11-20)](https://www.threatfabric.com/blogs/sturnus-banking-trojan-bypassing-whatsapp-telegram-and-signal)
* [ESET: PromptSpy Android Threat Using GenAI (2026-02-19)](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-of-android-threats-using-genai/)
* [ThreatFabric: Bazuka Fraud Framework (2026-11-18)](https://www.threatfabric.com/blogs/bazuka-the-fraud-framework-that-can-do-it-all)
* [Cleafy: Klopatra Banking Trojan (2025-09-30)](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
- [`[sample] GodFather_com.melting.mantaught_20116083.md`](./samples/%5Bsample%5D%20GodFather_com.melting.mantaught_20116083.md) — 2024-01 极简 7 权限实测（空白应用名 `""` + AOSP 测试密钥 + `canRequestEnhancedWebAccessibility` + 9 项全量破坏性设备管理策略 + 四语种自动点 Allow + `TYPE_ACCESSIBILITY_OVERLAY`）
