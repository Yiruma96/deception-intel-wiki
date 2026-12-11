# [事件] Huntress复盘macOS端tmp目录MacSync窃密拦截案（2026-03）：阻断凭证Cookie与加密钱包外泄的端侧响应链

* **攻击类型**：高危权限诱导 · 伪装系统安全弹窗窃密（Infostealer）
* **活跃时间与地区**：2026 年 3 月（2026-03-18 披露） · 地区未披露 · 1 起企业 macOS 终端实网拦截事件（1 名员工受诱骗触发，目标清单覆盖 200+ 种加密货币钱包）
* **涉事软件与样本**：伪装弹窗名称 `macOS Protection Service`；恶意家族 `MacSync`；本地暂存目录 `/tmp/salmonela/`（拼写错误命名）；利用系统原生 `curl` 执行外传尝试；涉及高危权限为解锁 `Apple Keychain` 与读取本地凭证/Cookie/钱包；原文未披露具体样本哈希与 C2 域名。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装系统安全弹窗与密码诱导

* **行为序列与强迫交互**：
  1. 受害企业一名 macOS 员工在日常使用中遇到伪装为官方安全服务的恶意弹窗（`"macOS Protection Service"`）。
  2. 该弹窗以“授权访问所需操作”为由要求输入设备密码，员工误以为属于系统常规安全提示而交出口令，直接启动了 `MacSync` 窃密载荷。
* **真实诱骗原话 / 界面文案**：

> **【伪装 macOS 系统弹窗标题与正文】**
> * `"macOS Protection Service"`（macOS 保护服务）
> * `"In order to process action required. Input device password to authorize your access."`（为处理所需操作，请输入设备密码以授权您的访问。）

#### 阶段 2：解锁钥匙串与高危数据访问授权

* **行为序列与强迫交互**：
  1. `MacSync` 利用诱骗获得的设备密码解锁目标设备的 `Apple Keychain`，借此获得原本受系统保护的高敏凭据读取能力。
  2. 载荷随即在当前用户权限下展开对本地浏览器、系统凭证及资产目录的全面访问。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：批量搜刮凭证、Cookie 与加密钱包并暂存 `/tmp`

* **行为序列与强迫交互**：
  1. `MacSync` 快速枚举并窃取 Chrome Cookie、Safari 数据、Apple Keychain 凭据、已保存登录口令、个人笔记（notes）、磁盘敏感文档以及 200 余种加密货币钱包数据。
  2. 全部待外泄数据被统一归集并写入本地临时目录 `/tmp/salmonela/`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：打包外传尝试与端侧 SOC 截断遏制

* **行为序列与强迫交互**：
  1. `MacSync` 将 `/tmp/salmonela/` 目录内容打包为压缩包，调用系统自带 `curl`（LOOBin）尝试通过 HTTP POST 请求外传至攻击者 C2 域名，并企图在回传完成后删除压缩包以清除痕迹。
  2. Huntress Managed EDR 实时捕获该恶意进程及 `curl` 外传前置动作，24/7 AI-Centric SOC 分析师核验行为模式后立即对受影响 macOS 终端实施网络隔离，阻断数据外泄并协助客户在不重装系统的情况下完成清除与会话/密码轮换。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Something Phishy in the /tmp Folder - Huntress](https://www.huntress.com/blog/huntress-stops-mac-infostealer-before-damage)
