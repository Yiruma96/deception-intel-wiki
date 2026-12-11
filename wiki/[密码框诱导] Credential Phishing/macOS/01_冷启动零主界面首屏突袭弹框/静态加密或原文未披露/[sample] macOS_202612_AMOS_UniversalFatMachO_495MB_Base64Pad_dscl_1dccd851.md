# [sample] macOS 2026-12 AMOS 通用胖二进制 Mach-O（4.95 MB Base64 膨胀与 Mozilla 后台组件马甲实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 通用胖二进制 Mach-O 窃密器（假 DMG 诱饵 + 冒充浏览器后台组件签名 + Base64 膨胀 + 假系统密码弹窗）
* **活跃时间与地区**：2026-12-06（首次捕获） · 全球（macOS 桌面端） · 单包实样大小 `4,956,672` 字节（`4.95 MB`，原始文件名 `macho_1dccd851525d.bin`）
* **涉事软件与样本**：
  * **伪装载体**：热门生产力工具或破解软件 DMG 镜像；代码签名 `CodeDirectory` 标识冒充 Mozilla/Firefox 后台更新组件
  * **恶意家族**：`AMOS-Universal-MachO`（`AMOS / AtomicStealer`）
  * **签名标识（Ad-Hoc）**：`signing_id=com.mozilla.background`（`adhoc=true`，`signed=true`，无开发者证书，无 `entitlements`）
  * **情报标签**：`AMOS, ClickFix, Foxveil, Mach-O, macho, macOS`
  * **SHA-256**：`1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61`
  * **样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-Universal-MachO_1dccd851525d_1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-Universal-MachO_1dccd851525dce9c.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪装 DMG 镜像投递）

* **行为序列与强迫交互**：
  1. 攻击者以热门生产力工具或破解应用 DMG 镜像为诱饵分发 `4,956,672` 字节的通用胖二进制 Mach-O（兼容 Intel `x86_64` 与 Apple Silicon `arm64` 双架构，受害者无需区分芯片型号即可执行）。
  2. 引导受害者通过拖拽终端执行或右键打开方式绕过 Gatekeeper 拦截并运行主二进制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：系统组件马甲伪装与高熵膨胀绕过

* **行为序列与强迫交互**：
  1. 样本在 Mach-O `CodeDirectory` 中将 `signing_id` 伪造为 `com.mozilla.background`（`adhoc` 签名），冒充 Mozilla/Firefox 后台更新组件以降低用户和进程监控戒心。
  2. 二进制内部填充超大体积高熵 Base64 编码块，将主体代码与敏感字符串完全掩盖（静态可读字符串近乎为零），同时稀释静态扫描与部分沙箱体积检测。
  3. 程序运行时经其唯一导入符号 `_system` 唤起底层命令执行流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与浏览器升级/系统密码框索密

* **行为序列与强迫交互**：
  1. 结合 `com.mozilla.background` 身份伪装与 AMOS 家族动态交互模式，程序在运行时先以「Firefox 更新 / 后台组件」或「macOS 系统偏好设置变更」名义构造上下文（如先行展示更新提示以降低戒心），随后通过 `osascript` 等方式弹出模态假系统密码框。
  2. 窗口配备带掩码的密码输入框与「安装 / 取消」类按钮，诱骗用户输入本机登录密码；档案记录后续通过 `dscl` 校验密码有效性，并可能联动请求辅助功能与全盘访问等 TCC 授权。
* **真实诱骗原话 / 界面文案**：

> **【同族动态参考弹窗文案（注：本样本静态字符串被 Base64 编码掩盖，以下为结合本包 `com.mozilla.background` 身份的同族参考文案，非本包字节直出）】**
> * 「后台组件需要您的登录密码以完成更新」
>
> **【同序列参照弹窗界面文案（来自参照实图）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置想要进行更改。键入密码以允许此操作。”）

![阶段 3 实景（同序列真实参照）：启动或安装前置模态索密态，灰色系统风格弹窗配橙色挂锁图标，提示“System Preferences wants to make changes. Type your password to allow this.”，下方为密码输入框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 4：凭证窃密外传与假兼容性报错退场掩护

* **行为序列与强迫交互**：
  1. 获取登录密码后，恶意程序搜刮 macOS 钥匙串（`login.keychain-db`）、浏览器凭据与加密货币钱包数据，压缩打包并通过 `curl` 上传至 C2（档案记录包含 `dscl`/`tcc`/`curl`/`bash`/`zsh` 原语面）。
  2. 后台外传完成后，同序列退场策略在前台故意弹出伪造的「版本不兼容 / 缺少组件或扩展」错误提示窗口，诱导用户相信应用因兼容性问题无法在当前 Mac 打开，或诱使其按快捷键触发「Compatibility Wizard」进一步掩盖/延续动作，消除受害者疑虑。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照退场报错页面文案（来自参照实图）】**
> * `"Please click the ▶️ button on the top bar to continue. The file couldn't be opened due to a compatibility issue. This usually happens when required components or extensions are missing. Launching the "Compatibility Wizard" with ▶️ (or ⌘+R) will resolve the issue. It will automatically install the latest components and required extensions."`（“请点击顶部栏的 ▶️ 按钮以继续。由于兼容性问题，无法打开该文件。这通常在缺少必需组件或扩展时发生。使用 ▶️（或 ⌘+R）启动‘兼容性向导’将解决此问题，它将自动安装最新组件和必需扩展。”）

![阶段 4 实景（同序列真实参照）：凭据窃密完成后在前台弹出的伪造兼容性错误提示界面，白底页面提示因缺少组件或扩展导致兼容性问题无法打开，并引导点击顶部栏按钮或按 ⌘+R 启动“Compatibility Wizard”](../../../../assets/samples/macos/ref_lab_darktrace_fake_compat_error.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 头部与双架构特征**：
  * 文件大小 `4,956,672` 字节，通用胖二进制魔数 `0xcafebabe`，支持 `x86_64` 与 `arm64` 双架构（`macho.arch=x86_64`，`ncmds=17`，`sym_count=47`）。
* **伪装代码签名与符号表**：
  * `code_sig.signed=true`、`adhoc=true`、`signing_id=com.mozilla.background`，`certs=[]`、`entitlements=[]`——在无官方签名证书的情况下直接以伪造标识冒充 Mozilla 后台组件。
  * 导入框架列表为空（`frameworks=[]`），外部命令执行导入符号仅见 `_system`。
* **Base64 体积膨胀与静态边界**：
  * 二进制可打印字符比例为 `0.001`，本地磁盘提取的 `16,831` 条字符串绝大部分为高熵 Base64 填充块，`high_value_strings` 与 `urls` 均为空；纯静态文本层无法直接读出明文 C2、弹窗文本或 `dscl` 参数，相关 `dscl`/`tcc`/`curl`/`bash`/`zsh` 行为面与弹窗交互来自样本情报档案与 AMOS 同族动态参考。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无新增独立外部网页 URL（关联父事件专题：`[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]`）。
* **真实下载样本**：
  * **样本来源**：MalwareBazaar 在野捕获实样（首次捕获：`2026-12-06`）
  * **SHA-256**：`1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61`
  * **样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AMOS-Universal-MachO_1dccd851525d_1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AMOS-Universal-MachO_1dccd851525dce9c.macho`
  * **本地语料路径**：[1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/1dccd851525dce9c/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.macho) ｜ [1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/1dccd851525dce9c/1dccd851525dce9c4092addff075d6a675e2acb873e3cb6b6ca0cdc407c52d61.zip)
