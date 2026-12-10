# [sample] macOS 2026-12 AMOS 5.15 MB Base64 膨胀窃密 Mach-O（Ad-Hoc 签名与高熵填充实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 通用胖二进制 Mach-O 窃密器（假安装器/ClickFix 投递 + 高熵 Base64 体积膨胀 + 假系统密码弹窗）
* **活跃时间与地区**：2026-12-06（首次捕获） · 全球（macOS 桌面端） · 单包实样大小 `5,153,328` 字节（`5.15 MB`，原始文件名 `macho_76ead2b7aeae.bin`）
* **涉事软件与样本**：
  * **伪装载体**：未签名/未公证安装器或热门工具（亦配合 ClickFix 终端执行引导）
  * **恶意家族**：`AMOS-Base64Padded-MachO`（`AMOS / AtomicStealer`）
  * **签名标识（Ad-Hoc）**：`signing_id=5130c63c1639050d7b2838a58488e454e67c5bde`（`adhoc=true`，无开发者证书，无 `entitlements`）
  * **情报标签**：`AMOS, ClickFix, Foxveil, Mach-O, macho, macOS`
  * **SHA-256**：`76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-Base64Padded-MachO_76ead2b7aeae_76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-Base64Padded-MachO_76ead2b7aeae0c38.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（假安装器与 ClickFix 引导落地）

* **行为序列与强迫交互**：
  1. 攻击者以伪装的破解软件/实用工具安装器或 ClickFix 终端粘贴指令为诱饵，将 `5,153,328` 字节的通用胖二进制 Mach-O（兼容 `x86_64` 与 `arm64` 双架构）投递至受害者 macOS 设备，诱导其双击运行或通过终端启动。
* **真实诱骗原话 / 界面文案**：原文未披露本样本独有的落地前引导逐字话术；在同行为序列参考页面中，引导文案以分步命令行安装形式提示用户复制指令、打开终端粘贴回车并输入设备密码以确认安装。

![阶段 1 实景（同序列真实参照）：面向开发与终端场景的 ClickFix 命令行安装引导页与密码弹窗联动画面，展示深色终端窗口执行解码脚本、页面下方分步引导复制命令与输入设备密码，并叠层弹出提示输入密码的黄色警告三角弹窗](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：体积膨胀伪装与进程拉起

* **行为序列与强迫交互**：
  1. 该变种采用 `adhoc` 自签名（无正式 Apple 开发者证书与权限声明），并在二进制内注入海量高熵 Base64 膨胀/加密数据块，使文件体积膨胀至 `5.15 MB`，与同日 `4.95 MB` 变种（`1dccd851`）共同实现「一机一哈希」变异并稀释静态特征扫描。
  2. 二进制运行时通过其唯一导入的可执行原语 `_system` 调起 `zsh`/`bash` 及相关系统调用链，绕过静态字符串表的明文审查。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假系统密码框索密

* **行为序列与强迫交互**：
  1. 按照 AMOS 家族动态行为链与情报档案记录，程序在启动初始化阶段率先弹出伪装为「macOS / 系统更新 / System Preferences」的原生 `osascript` 或 `NSAlert` 模态密码框（附带 Apple 或系统设置挂锁图标及「好 / 取消」按钮），要求用户输入登录密码以继续安装或验证身份。
  2. 用户输入密码后，档案记录载荷会调用 `dscl` 实时校验开机密码真伪（若输入错误则循环弹窗索要，直至密码通过本地目录服务校验），并在同流程中叠加辅助功能、全盘访问或录屏等 TCC 授权诱导弹窗。
* **真实诱骗原话 / 界面文案**：

> **【同族动态参考弹窗文案（注：本样本静态字符串被 Base64 高熵块遮蔽，以下为 AMOS 同族参考文案，非本包字节直出）】**
> * 「请输入您的登录密码以继续安装」
> * 「macOS 需要验证您的身份」
>
> **【同序列参照弹窗界面文案（来自参照实图）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。键入密码以允许此操作。”）

![阶段 3 实景（同序列真实参照）：启动或安装前置模态索密态，灰色系统风格弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：多源凭证收割、外传与退场掩护

* **行为序列与强迫交互**：
  1. 凭据验证通过后，窃密模块结合 `Security.framework` 与壳层指令搜刮 macOS 钥匙串（Keychain）、浏览器密码与 Cookie、Apple Notes 以及加密货币钱包文件，打包压缩后经 `curl` POST 外传至远端 C2。
  2. 在同行为序列退场阶段，界面弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」警告窗口，诱导受害者主动退出映像以掩盖后台窃密行为。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错弹窗文案（来自参照实图）】**
> * `"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出磁盘映像。）

![阶段 4 实景（同序列真实参照）：凭据窃密完成后弹出的伪造损坏警告尾窗，深色系统弹窗配黄色警告三角，提示应用已损坏且无法打开、建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与架构特征**：
  * 文件大小 `5,153,328` 字节，通用胖二进制（Universal Fat Mach-O）魔数 `0xcafebabe`，同时包含 `x86_64` 与 `arm64` 双架构切片（`macho.arch=x86_64`，`ncmds=19`，`sym_count=82`）。
* **导入符号与签名属性**：
  * 链接框架包含 `/System/Library/Frameworks/Security[.]framework/Versions/A/Security`，导入可执行符号表仅直接暴露 `_system` 作为外部命令执行入口。
  * 代码签名为 `adhoc=true`、`signed=true`，`signing_id=5130c63c1639050d7b2838a58488e454e67c5bde`，`certs=[]`、`entitlements=[]`。
* **高熵 Base64 膨胀与静态边界**：
  * 二进制可打印字符比例仅 `0.001`，在本地提取的 `15,784` 条字符串中绝大多数为高熵 Base64 填充/加密块，`high_value_strings` 与 `urls` 均为空；本地磁盘字节层面未直接提取到明文 C2、弹窗文本或 `dscl` 字面量，情报档案所述的 `dscl`、`tcc`、`curl`、`bash`、`zsh` 调用面及伪造密码框交互属于家族动态行为与解码后原语特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页 URL（关联父事件专题：`[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]`）。
* **真实下载样本**：
  * **样本来源**：MalwareBazaar 在野捕获实样（首次捕获：`2026-12-06`）
  * **SHA-256**：`76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-Base64Padded-MachO_76ead2b7aeae_76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-Base64Padded-MachO_76ead2b7aeae0c38.macho`
  * **本地语料路径**：[76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/76ead2b7aeae0c38/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.macho) ｜ [76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/76ead2b7aeae0c3865ea28797d61e5be5d23b5e034f06c0ee7725433673cc74f.zip)
