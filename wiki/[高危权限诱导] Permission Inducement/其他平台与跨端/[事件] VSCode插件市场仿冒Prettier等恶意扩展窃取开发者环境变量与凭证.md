# [事件] VSCode插件市场仿冒Prettier等恶意扩展窃取开发者环境变量与凭证

* **攻击类型**：高危权限诱导 · 官方 IDE 插件市场品牌劫持（Brandjacking）与无文件窃密木马投递
* **活跃时间与地区**：2025 年 11 月 21 日 11:34:12 UTC 上架，约 4 小时内由 Checkmarx Zero 联合微软下架（2025 年 12 月 5 日更新披露同活动追加仿冒扩展亦被清除） · 全球开发者群体（主要针对 Windows 研发主机） · 移除前累计记录 6 次下载、3 次安装
* **涉事软件与样本**：恶意仿冒扩展 `prettier-vscode-plus`（完整标识 `publishingsofficial.prettier-vscode-plus`，展示名 "Prettier Plus"，发布者账号 `publishingsofficial`，复刻正版扩展 `esbenp.prettier-vscode`）；载荷托管提交 `https://github[.]com/biwwwwwwwwwww/vscode/commit/672525f0a8c826a69ca6a5961ad496cee29d9072.patch`；最终恶意家族 `Anivia Stealer`（入口点 `Anivia.AniviaCRT`）；原文未披露样本文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：官方插件市场品牌劫持与仿冒上架

* **行为序列与强迫交互**：
  1. 攻击者完整复刻热门代码格式化扩展 `esbenp.prettier-vscode` 的功能代码、说明风格与品牌视觉元素，并在其中植入恶意载荷调用逻辑。
  2. 通过新注册发布者账号 `publishingsofficial` 将伪造扩展命名为 `prettier-vscode-plus`（对外展示为 "Prettier Plus"）上架至微软官方 Visual Studio Code Marketplace，借助开发者对 “Prettier” 品牌的既有信任诱导搜索与误装。
* **真实诱骗原话 / 界面文案**：

> **【插件市场仿冒名称与发布者标识】**
> * `"Prettier Plus"`（扩展标识：`publishingsofficial.prettier-vscode-plus`，借正版 "Prettier" 品牌名与 `publishingsofficial` 发布者名诱导开发者安装）

#### 阶段 2：一键安装与无感知继承本机开发权限

* **行为序列与强迫交互**：
  1. 开发者在官方 IDE 市场搜索并点击安装该仿冒扩展，由于扩展同时保留了正版格式化工具外在表现，受害者不易察觉异常。
  2. VSCode 扩展默认运行于当前操作系统用户权限上下文中，安装激活过程中无需触发额外系统级高危授权弹窗，即可直接继承读写本地文件系统、派生脚本进程及发起外联网络请求的全部能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：远程载荷拉取与多阶段内存加载

* **行为序列与强迫交互**：
  1. 恶意扩展在后台从指定 GitHub 仓库提交获取经 Base64 编码的加密载荷数据块。
  2. 扩展向 Windows `%TEMP%` 目录写入临时 VBScript 引导脚本并触发执行，借助 PowerShell 进程绕过脚本执行策略完成二阶段加载，随即等待数秒后自删临时文件以减少磁盘取证痕迹。
  3. 载荷在内存中通过预置 AES 密钥解密出可执行字节流，并采用反射加载机制直接调用 `Anivia.AniviaCRT` 入口点，规避恶意二进制直接落盘引发的静态查杀。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：沙箱规避与研发主机凭据隐私窃取

* **行为序列与强迫交互**：
  1. 激活前执行环境检测（校验 CPU 核心数量与可用内存容量），若命中低配沙箱或分析环境特征则规避执行。
  2. 确认处于真实 Windows 主机后，`Anivia Stealer` 变体采集并外传受害开发者的系统凭据、主机元数据以及私人通信内容（如 WhatsApp 聊天记录）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段无文件加载架构**：载荷将执行链拆分为“外部代码托管拉取编码数据 -> 临时脚本引导器唤醒解释器 -> 内存 AES-CBC 解密 -> .NET 反射加载（`[Reflection.Assembly]::Load`）调用 `Anivia.AniviaCRT`”，磁盘仅短暂出现过渡脚本并迅速清除。
* **品牌混杂与反分析对抗**：直接基于正版 Prettier 扩展代码分叉以混杂大量合法逻辑降低人工审计警惕；运行期通过硬件资源阈值识别自动化分析沙箱。
* **端侧防御要点**：研发终端应对 IDE 扩展启用官方发布者认证核验与组织级白名单策略，限制非官方渠道插件安装，并结合 EDR 监控 IDE 宿主进程异常派生脚本解释器及内存反射加载行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Checkmarx Zero: Malicious Prettier Alternative in VSCode Marketplace](https://checkmarx.com/zero-post/checkmarx-zero-takes-down-malicious-prettier-alternative-found-in-vscode-marketplace)
