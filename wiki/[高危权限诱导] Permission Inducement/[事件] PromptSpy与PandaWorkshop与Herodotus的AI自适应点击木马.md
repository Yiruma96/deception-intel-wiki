# [事件] PromptSpy、Panda Workshop（RATHat）与 Herodotus：AI 自适应点击与拟人输入木马

* **攻击类型**：高危权限诱导
* **活跃时间与地区**：2025–2026 · 欧洲、拉美（阿根廷/巴西）及东南亚（Android）
* **涉事软件与样本**：PromptSpy（ESET 披露首款运行时调用 Gemini 的 Android 木马）、Panda Workshop / RATHat 新一代云控工厂（无障碍自配对无线调试 + Go 驻留服务 + 双端调用 Gemini）、Herodotus（伪装意大利 `Banca Sicura` / 巴西 `Modulo Seguranca Stone`，C2 `*.google-firebase[.]digital`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | 通过钓鱼页面或侧载投放器将恶意 APK 伪装成系统更新、安全模块（如 `Banca Sicura`、`Modulo Seguranca Stone`）或金融工具进行分发。 | **【伪装系统或安全模块更新】**<br>诱导受害者下载安装所谓银行「安全模块」或系统升级组件。 |
| **2. 诱导进入/下载** | 侧载安装后请求开启系统「无障碍服务（Accessibility Service）」；RATHat（Panda Workshop）面板按周期自动重编译并重签名样本以逃避哈希查杀。 | — |
| **3. 端内强迫交互** | • **PromptSpy 大模型自适应多任务锁定**：运行时将当前屏幕信息发送给预置的 Google Gemini 模型，动态获取针对不同品牌 Android 桌面（OEM Launcher）的分步操作指引，自动在最近任务列表中将自身「加锁固定（Pinned）」，并用透明覆盖层阻断用户点击卸载按钮；<br>• **Panda Workshop 5 秒无线调试越权**：一旦获授无障碍权限，自动开启系统「无线调试（Wireless Debugging）」并与本机 ADB 守护进程自配对，释放独立于应用权限模型之外的原生 Go 后门与 FRP 反向隧道（即使卸载原 APK 在重启前依然存活），遇陌生机型 UI 卡点时直接询问大模型该点击何处。 | — |
| **4. 盗刷/收割** | • **Herodotus 拟人慢速击键绕过行为风控**：展示全屏等待遮罩掩护后台操作，同时操作员勾选面板 `"Delayed text"` 将转账收款人与金额拆分为单字符并按随机时间间隔逐字输入，规避银行行为生物特征风控（Behavioral Biometrics）；<br>• **短信余额评估与 VNC 盗刷**：Panda Workshop 利用大模型解析受害者短信自动估算银行卡余额，配合实时屏幕流完成高价值账户优先盗刷。 | **【伪装安全核验等待遮罩】**<br>「Please wait a few moments... Verifying your credentials...」 |

### 汇聚信源与样本
* [ESET WeLiveSecurity: PromptSpy Ushers in the Era of Android Threats Using GenAI (2026-02-19)](https://www.welivesecurity.com/en/eset-research/promptspy-ushers-in-era-android-threats-using-genai/)
* [安全内参：安卓手机间谍软件正利用生成式 AI 进入一个新阶段 (2026-02-20)](https://www.secrss.com/articles/87938)
* [Cleafy Labs: From BlackCat to Panda Workshop — Inside the Evolving C2 Panel Behind RATHat (2026-09-28)](https://www.cleafy.com/cleafy-labs/from-blackcat-to-panda-workshop-inside-the-evolving-c2-panel-behind-rathat)
* [ThreatFabric: New Android Malware Herodotus Mimics Human Behaviour to Evade Detection (2025-10-28)](https://www.threatfabric.com/blogs/new-android-malware-herodotus-mimics-human-behaviour-to-evade-detection)
* [威胁猎人：2026 威胁研究归档《零恶意代码手机银行盗刷：屏幕共享与无线调试远控研究》(2026-11-30)](https://www.threathunter.cn/research/archive/2026)
