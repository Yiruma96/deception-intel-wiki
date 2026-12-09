# [sample] macOS_ViaCrackSite_ApplicationV11_DMG_08ff8a65（2024-02-14 盗版破解站投毒 application_v1.1.dmg 实样：662KB 无公证通用安装镜像诱导绕过拦截）

* **攻击类型**：高危权限诱导 · 盗版破解站通用命名 `.dmg` 镜像分发 + Gatekeeper「右键打开 / 仍要打开」绕过 + `osascript` / Shell 提权投放
* **活跃时间与地区**：2024 年 2 月 14 日首次捕获（来源 MalwareBazaar） · 面向全球 macOS 盗版软件下载用户（具体受害人数与地区分布未披露） · 单个 DMG 镜像体积 `661,658` 字节（约 661.7 KB），解包后内层约 `3,228,160` 字节
* **涉事软件与样本**：
  * **原始交付文件名**：`application_v1.1.dmg`（去品牌化通用版本号命名，便于破解站批量替换分发）
  * **恶意家族与标签**：`ViaCrackSite-DMG`（MalwareBazaar 情报标签：`DMG, MacOS, ViaCrackSite`；关联同族 `InstallCore` / `SilverInstaller` 手法）
  * **内层签名标识**：ad-hoc 临时签名 `AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b`（`signed=true`、`adhoc=true`、`certs=[]`、`entitlements=[]`，无公证）
  * **关键系统调用与工具字符串**：`_system`、`__ZNSt3__120__throw_system_errorEiPKc`、`osascript`
  * **样本 SHA-256**：`08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4`
  * **归档 ZIP SHA-256**：`e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ViaCrackSite-DMG_08ff8a6500d6_08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ViaCrackSite-DMG_08ff8a6500d623b0.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：盗版破解站去品牌通用镜像投递

* **行为序列与强迫交互**：
  1. 2024 年 2 月 14 日捕获的该实样通过盗版破解软件索引站投放，下载页以「破解应用 / `application_v1.1`」名义引导寻找破解工具的用户下载体积仅 `661,658` 字节的安装镜像 `application_v1.1.dmg`。
  2. 采用去品牌化的通用版本号命名方式，使同一模板壳体可在不同破解软件索引条目中批量替换复用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段下载页具体逐字文案。

![阶段 1 实景（同序列参考图）：Safari 打开诱导安装页面展示终端命令安装步骤并弹出原生 Installer 密码授权框](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：无公证镜像拦截与「右键打开 / 仍要打开」绕过引导

* **行为序列与强迫交互**：
  1. 静态解包显示内层 App 仅采用 ad-hoc 临时签名（`AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b`），无 Apple 开发者证书链与公证记录，用户双击执行必然触发 macOS Gatekeeper 阻断提示。
  2. 参照同族 `InstallCore` / `SilverInstaller` 分发手法，投放页面或挂载向导提供「右键点击打开」或前往「隐私与安全性」点击「仍要打开」的操作指引，诱使目标主动绕过系统侧载防线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（系统拦截态参照）：macOS Gatekeeper「Not Opened」系统安全告警，提示无法验证应用是否安全](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景（系统放行态参照）：macOS 系统设置「隐私与安全性」面板显示应用被阻止提示与「Open Anyway（仍要打开）」按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：Finder 挂载背景大图引导与 `osascript` 权限/凭据索取

* **行为序列与强迫交互**：
  1. DMG 挂载后展示包含背景图像的 Finder 安装窗口（静态确认 `has_bg_image=true`），按拖拽安装范式引导用户将应用拖入 `Applications` 文件夹或仿冒安装向导界面点按「继续 / 安装」。
  2. 内层 3 架构 Mach-O 可执行体（`x86_64` × 2 + `arm64`）导入 `_system` 并携带 `osascript` 字符串；由于本身无任何 Entitlements 权限声明，无法静默访问 TCC 保护数据，后续需借助 `osascript` 调用 AppleScript 弹出系统样式对话框索取管理员凭据或权限授权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（DMG 内层 `osascript` 具体执行脚本内容未在静态层提取）。

#### 阶段 4：窃密与二阶段载荷落地（静态未明文暴露）

* **行为序列与强迫交互**：
  1. 根据 MalwareBazaar 情报与同族案件定性，该盗版站投放样本在获取用户放行与授权后，用于窃取浏览器数据、系统钥匙串或拉取二阶段窃密木马载荷。
  2. 因外层压缩与载荷内部逻辑封装，具体 C2 地址与外传载荷需结合动态沙箱运行进一步还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层容器与压缩特征**：
  * 磁盘实样 `application_v1.1.dmg` 体积 `661,658` 字节，首 8 字节包含 `fd377a585a000000`（XZ 容器魔数特征），部分通用解析链路会因 UDIF + LZFSE（`0x80000008`）封装返回 `unsupported_compression:[0x2, 0x80000008, 0xffffffff]` 从而屏蔽常规静态扫描。
  * 深度 DMG 解包结构记录：`decompressed_bytes=3,228,160`、`has_bg_image=true`，内层包含 3 个 Mach-O 切片（`x86_64` × 2 + `arm64`）。
* **内层 Mach-O 签名与符号锚点**：
  ```text
  signed=true, adhoc=true
  signing_id=AppleApp-55554944921dafde5e6e3433bfff0bff1a247c0b
  certs=[], entitlements=[]
  LC_SYMTAB imports: _system, __ZNSt3__120__throw_system_errorEiPKc (sym_count: 339/340)
  Strings hit: osascript (high_value_strings & dmg_strings)
  ```
* **URL 静态边界**：内层提取到的 URL 仅包含 Adobe XMP 命名空间（`http://ns.adobe.com/...`、`http://purl.org/...`），未在静态明文中暴露恶意 C2 域名与 `osascript` 完整脚本正文。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本档案基于 MalwareBazaar 情报标签及本地实样静态逆向整理）。
* **真实下载样本**：
  * **样本来源池**：`MalwareBazaar_MacLocal`（首次捕获日期：`2024-02-14`，标签：`DMG, MacOS, ViaCrackSite`）
  * **样本 SHA-256**：`08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4`（归档 ZIP SHA-256：`e9b168133206febb08a777786ad536e1fb9bf1095e72bc563fe978ab867d238b`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ViaCrackSite-DMG_08ff8a6500d6_08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ViaCrackSite-DMG_08ff8a6500d623b0.dmg`
    * 辅助解包留存：`corpus/samples/unpacked/08ff8a6500d623b0/08ff8a6500d623b062dcef8a2ef6fc141c1871f7a84b42f842d470fee26070c4.dmg`
