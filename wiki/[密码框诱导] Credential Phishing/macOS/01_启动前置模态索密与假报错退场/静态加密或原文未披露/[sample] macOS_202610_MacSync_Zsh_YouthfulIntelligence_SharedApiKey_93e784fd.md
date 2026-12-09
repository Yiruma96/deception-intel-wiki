# [sample] macOS 2026-10 MacSync .zsh 窃密器（跨活动共享密钥与云端流式脚本加载实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS `.zsh` 无文件加载器（ClickFix 终端引导 + 伪造系统密码弹窗窃密）
* **活跃时间与地区**：2026-10-29（首次捕获） · 全球（macOS 桌面端） · 单包实样大小 `1,450` 字节（原始文件名 `stage1_93e784fdb589.zsh`）
* **涉事软件与样本**：
  * **伪装载体**：伪装开发者/终端修复安装引导（ClickFix 命令行粘贴执行）与 Apple 风格伪装容器
  * **恶意家族**：`MacSync-Stealer`（`MacSync`）
  * **情报标签**：`ClickFix, macOS, MacSync, stealer, zsh`
  * **档案记录外联与暂存指标（已去活）**：`youthfulintelligence[.]com/dynamic?txd=f2bf008c...&pwd=$1`、`api-key: 5190ef1733183a0dc63fb623357f56d6`、`/tmp/osalogging[.]zip`（注：本地静态核验外层 `.zsh` 仅见 `base64`+`gunzip`+`eval` 加密外壳，上述域名与密钥来自样本情报档案记录）
  * **SHA-256**：`93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-Stealer_93e784fdb589_93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-Stealer_93e784fdb589d936.zsh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（ClickFix 命令行修复引导）

* **行为序列与强迫交互**：
  1. 攻击者通过面向开发者或终端用户的网页修复/安装引导页面（ClickFix 话术），诱导受害者复制看似用于修复组件或安装依赖的命令行指令。
  2. 引导页面要求受害者打开 macOS 本地「终端（Terminal）」，粘贴命令并按回车执行，从而在用户主动交互下落地或触发 `stage1_93e784fdb589.zsh`（`1,450` 字节）。
* **真实诱骗原话 / 界面文案**：原文未披露本样本独有的引流页面逐字话术；在同行为序列参考页面中，引导文案以分步命令行安装形式提示用户复制指令、打开终端粘贴回车并输入设备密码以确认安装。

![阶段 1 实景（同序列真实参照）：面向开发与终端场景的 ClickFix 命令行安装引导页与密码弹窗联动画面，展示深色终端窗口执行解码脚本、页面下方分步引导复制命令与输入设备密码，并叠层弹出提示输入密码的黄色警告三角弹窗](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：无文件解码与内存执行（脚本脱壳脱离终端）

* **行为序列与强迫交互**：
  1. `.zsh` 脚本在本地直接利用系统内建工具对 `heredoc` 中内嵌的 Gzip 压缩 Base64 数据块执行 `base64 -D | gunzip` 解码。
  2. 解码结果不落盘为独立的 Mach-O、DMG 或 PKG 安装包，而是直接通过 `eval "$d30185"` 在内存上下文中求值运行，规避基于可执行文件签名和静态明文关键字的检测。
  3. 依据关联情报档案记录，其内层逻辑随后通过 `curl` 携带硬编码请求头 `api-key: 5190ef1733183a0dc63fb623357f56d6` 请求轮换域名 `youthfulintelligence[.]com/dynamic?txd=f2bf008c...&pwd=$1`，并将云端返回的脚本直接通过管道喂给 `osascript` 执行（该 `api-key` 与外传暂存路径 `/tmp/osalogging[.]zip` 在 8 天后活跃的同家族样本 `cd86aee4` 中保持完全一致）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假密码框索密

* **行为序列与强迫交互**：
  1. 载荷在展示任何真实应用功能界面之前，先行在屏幕居中弹出模态伪造系统密码框（或通过仿 Apple 伪装容器与流式 `osascript` 对话框呈现），冒充 macOS 系统设置（`System Preferences`）、系统更新或安全组件校验请求权限变更。
  2. 对话框提供带掩码的密码输入框与「确认 / 取消」类交互按钮，强迫用户输入 macOS 本机开机/登录密码以继续后续流程。
* **真实诱骗原话 / 界面文案**：

> **【同族动态参考弹窗文案（注：本样本静态内层载荷未解密，非本包明文直出）】**
> * 「请输入 macOS 密码以继续」
>
> **【同序列参照弹窗界面文案（来自参照实图）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。键入密码以允许此操作。”）

![阶段 3 实景（同序列真实参照）：启动或安装前置模态索密态，灰色系统风格弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：窃密打包外传与退场掩护

* **行为序列与强迫交互**：
  1. 获取用户输入的系统登录密码后，后台窃密逻辑收集本地钥匙串、浏览器凭据、iCloud 数据与加密货币钱包等敏感资产，并按档案记录打包暂存至 `/tmp/osalogging[.]zip` 后外传至控制端。
  2. 为掩盖后台静默窃密完成后的无功能异常，攻击序列在退场阶段弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」报错弹窗，诱导受害者主动点击「推出磁盘映像」清理现场、消除疑虑。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗文案（来自参照实图）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实参照）：凭据窃密完成后弹出的伪造损坏警告尾窗，深色系统弹窗配黄色警告三角，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **文件基础属性与魔数**：载体为纯文本 `.zsh` 脚本，大小 `1,450` 字节，文件头魔数 `0x23212f62`（`#!/b...`），可打印字符比例 `1.0`；`macho`、`dmg`、`xar_pkg` 容器均为空，属于单阶段无文件（fileless）脚本加载器。
* **两层编码与内存求值结构**：
  * 样本外层通过 `heredoc` 封装 Base64 编码的 Gzip 压缩流（Base64 串以 Gzip 魔数 `H4sIAJFf2WoA` 开头），先管道解压再直接交由 `eval` 执行：
    ```zsh
    d30185=$(base64 -D <<'PAYLOAD_m98372924415082' | gunzip)
    eval "$d30185"
    ```
* **静态可读边界与档案关联记录**：
  * 本地磁盘静态核验显示，外层 `.zsh` 仅包含上述装载与 `eval` 结构，静态提取的明文 `urls` 与密码输入框字符串均为零，Gzip 内层载荷在静态扫描中保持加密/压缩封装状态。
  * 结合样本情报档案与同家族对比分析，其内层解码后采用与第 43 波样本 `cd86aee4`（`seohumanoid[.]com`）相同的运营者密钥 `api-key: 5190ef1733183a0dc63fb623357f56d6`、外传暂存路径 `/tmp/osalogging[.]zip` 及云端流式 `curl | osascript` 执行模式，同时档案标注其目标交互形态包含绕过原生控件树的自绘伪装容器与流式 `osascript` 弹窗双路径。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页 URL（关联父事件专题：`[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]`）。
* **真实下载样本**：
  * **样本来源**：MalwareBazaar 在野捕获实样（首次捕获：`2026-10-29`）
  * **SHA-256**：`93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-Stealer_93e784fdb589_93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-Stealer_93e784fdb589d936.zsh`
  * **本地语料路径**：[93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zsh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/93e784fdb589d936/93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zsh) ｜ [93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/93e784fdb589d9363643830cb1bac90ea71d62b1bbbe0cb65ef3d3d81961a7b5.zip)
