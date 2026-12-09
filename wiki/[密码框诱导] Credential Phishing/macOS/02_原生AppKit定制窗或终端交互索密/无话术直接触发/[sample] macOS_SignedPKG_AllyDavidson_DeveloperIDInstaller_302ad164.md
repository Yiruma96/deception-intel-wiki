# [sample] macOS_SignedPKG_AllyDavidson_DeveloperIDInstaller_302ad164（有效 Apple 开发者证书签发恶意 PKG 实样：Developer ID Installer: Ally Davidson 4DU8QDZ7J7 零警告绕过 Gatekeeper）

* **攻击类型**：高危权限诱导 · 有效商业签名恶意 `.pkg`（XAR）安装包提权（零警告绕过 Gatekeeper + 原生 `Installer` 管理员密码授权 + 双层嵌套包脚本执行）
* **活跃时间与地区**：2026 年 12 月入库归档（样本原始捕获时间未披露） · 面向 macOS 桌面端用户（地区分布未披露） · 单个实样体积 `25,860` 字节（约 25.9 KB）
* **涉事软件与样本**：
  * **伪装应用**：`FPMPlayer`（内层子包 `FPMPlayer.pkg`，疑似伪装媒体播放器）
  * **恶意家族**：`Signed-PKG-Dropper`
  * **开发者签名与 Team ID**：档案记录为 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`（本地字节静态元数据提取未直接输出 `codesign` 证书字段）
  * **高危权限与执行面**：macOS 原生 `Installer` `root` 级管理员授权安装、`preinstall`/`postinstall` 安装脚本执行；关联父级事件指向封装恶意 MDM 注册 `.mobileconfig` 纳管并信任私有 CA
  * **样本 SHA-256**：`302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567`
  * **归档 ZIP SHA-256**：`1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Signed-PKG-Dropper_302ad1644228_302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Signed-PKG-Dropper_302ad1644228fadb.unknown`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投递与伪装安装包入口

* **行为序列与强迫交互**：
  1. 攻击者通过下载页面或邮件渠道向目标 macOS 用户投递极简 XAR 容器格式的 `.pkg` 安装包（全包仅 `25,860` 字节）。
  2. 安装包在内部目录结构中嵌入名为 `FPMPlayer.pkg` 的子包及 `Distribution`、`welcome.html`、`Resources` 资源结构，伪装为正常媒体播放器或辅助安装工具（同序列亦常见寄生研发构建引导或终端命令辅助安装场景）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态提取确认 XAR 内含 `welcome.html` 欢迎页文件，但正文内容未导出）。

![阶段 1 实景（同序列参考图）：Safari 打开终端安装引导页展示复制命令、粘贴回车与输入设备密码三步引导，Terminal 窗口执行 base64 解码命令并弹出原生 Installer 密码授权框](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：合法开发者签名绕过 Gatekeeper 校验

* **行为序列与强迫交互**：
  1. 与完全无签名的恶意包不同，档案记录该样本持有有效 Apple 安装包开发者证书 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`。
  2. 用户双击运行 `.pkg` 时，macOS Gatekeeper 将其识别为有效开发者签发包并直接零警告放行；若同类样本在证书失效或未公证场景下触发系统 `"Not Opened"` 阻断弹窗，同序列攻击会进一步诱导用户进入「隐私与安全性」设置点击「仍要打开」完成人工放行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（系统拦截态参照）：未公证载荷在 macOS 下触发的 Gatekeeper「Not Opened」系统警告弹窗，提示 Apple 无法验证其不含恶意软件并提供 Done 与 Move to Trash 按钮](../../../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景（系统放行态参照）：macOS 系统设置「隐私与安全性」面板显示应用被阻止提示及「Open Anyway（仍要打开）」按钮](../../../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：原生安装向导交互与管理员密码提权

* **行为序列与强迫交互**：
  1. Gatekeeper 放行后，系统拉起原生 `Installer` 安装向导并加载 `Distribution` 与 `welcome.html` 欢迎页，以标准「继续 / Agree / Install」安装流程推进交互。
  2. 当进入安装写入阶段时，`Installer` 弹出系统原生的管理员授权密码框，诱骗目标用户输入本地管理员口令以完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（静态未导出 `welcome.html` 欢迎页文本；管理员授权框为 macOS `Installer` 原生系统提权弹窗，非自绘假密码框）。

#### 阶段 4：双层嵌套包解包、安装脚本执行与持久化扩展

* **行为序列与强迫交互**：
  1. 用户输入管理员密码后，`Installer` 以 `root` 权限解包外层 XAR 中嵌套的子包 `FPMPlayer.pkg`（内含 `Bom`、`Payload`、`Scripts`、`PackageInfo` 四类组件）。
  2. 通过 `preinstall`/`postinstall` 脚本钩子以 `root` 权限执行隐蔽脚本或拉取二阶段载荷；档案关联父级事件指向在 `.pkg` 内封装恶意 MDM 注册 `.mobileconfig` 配置描述文件，诱导管理员完成设备纳管并信任攻击者私有 CA 以签发任意载荷（该样本的 `Scripts` 与 `Payload` 内容在静态元数据层级未解包，具体脚本命令与 MDM 负载待动态或深度解包核验）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **文件格式与体量反常特征**：磁盘实测为 `25,860` 字节（约 25.9 KB）的 XAR 容器，文件头魔数为 `78617221 001c0001`（ASCII `"xar!"`，头部 28 字节、版本 1）。正常桌面应用 `.pkg` 通常携带数 MB 至数十 MB 的完整程序主体，而 25 KB 级超轻量 XAR 包几乎不含常规应用负载，属于典型的脚本触发型或载荷封装型恶意安装包。
* **双层 XAR/PKG 嵌套目录结构（静态 TOC 实测）**：
  ```text
  XAR Container (25,860 bytes, magic: 78617221 001c0001)
  ├── Distribution
  ├── Resources
  ├── welcome.html
  └── FPMPlayer.pkg
      ├── Bom
      ├── Payload
      ├── Scripts
      └── PackageInfo
  ```
* **签名与静态提取边界**：样本档案记录签名证书主体为 `Developer ID Installer: Ally Davidson (4DU8QDZ7J7)`；本地磁盘静态元数据提取已确认 SHA-256、25,860 字节体积、XAR 魔数与双层 `FPMPlayer.pkg` TOC 结构，但 `welcome.html` 正文、`Scripts` 脚本实体、`codesign` 证书输出及关联的 `.mobileconfig` 载荷内容未在静态导出中提取。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本档案基于本地捕获样本静态元数据剖析及关联事件归档整理）。
* **真实下载样本**：
  * **样本来源池**：`MalwareBazaar_MacLocal`
  * **样本 SHA-256**：`302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567`（归档 ZIP SHA-256：`1b570e610407b738f9ab085ee5f35a50e6c2bc8e98a366137bb4155a3b2c0835`）
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Signed-PKG-Dropper_302ad1644228_302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Signed-PKG-Dropper_302ad1644228fadb.unknown`
    * 辅助解包留存：`corpus/samples/unpacked/302ad1644228fadb/302ad1644228fadb3a049f9c9ee81fba763dab4993f8f9f1187cb97ff3e67567.unknown`
