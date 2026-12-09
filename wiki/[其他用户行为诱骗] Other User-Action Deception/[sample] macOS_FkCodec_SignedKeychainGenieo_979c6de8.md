# [sample] macOS_FkCodec_SignedKeychainGenieo_979c6de8（macOS 有效签名假解码器 FkCodec：读取 login.keychain、浏览器扩展注入与 Genieo 联动实样）

* **攻击类型**：伪装软件社会工程投递与广告/凭据窃密木马（Trojanized Fake Codec Installer / Adware Dropper） · 滥用有效 Apple 开发者签名绕过 Gatekeeper，调用钥匙串 API 读取 `login.keychain`、篡改三大浏览器扩展配置并下载二阶段 `Genieo` 载荷
* **活跃时间与地区**：2014 年前后活跃于视频流媒体下载诱骗生态（Objective-See `FkCodec (Codecm, Vinstaller).zip` 历史归档实样） · 活跃地区、具体感染量与涉案金额未在公开样本档案中披露
* **涉事软件与样本**：
  * **伪装载体**：`FkCodec`（归档同时关联 `Codecm`、`Vinstaller`、`FkCodec.dmg`；工程编译路径 `/vidinstaller project.build/Objects-normal/x86_64/`）
  * **恶意家族**：`OSX.FkCodec`
  * **签名与包标识**：持有有效 Apple 开发者签名证书 `Developer ID Application: Sol Bernstain (5HTRL6T4WS)`（证书链 `Apple Certification Authority` → `Developer ID Certification Authority` → `Sol Bernstain (5HTRL6T4WS)`，`signing_id = mac.installer.mac-installer`）；`x86_64` Mach-O（`1,115,952` 字节，`ncmds = 23`）
  * **外联与二阶段载荷指标**：`hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg`（落盘 `/tmp/download/InstallGenieo.dmg`）、`hxxp://websearch[.]searchitwell[.]info`、`hxxp://setcanadagreaukt[.]info/?dp=hj8HDMr4rShEDetIAfqOhfs0pjU4rTrMhe8KDe90rHkMCzt7ofqZDMlLBM8ZgGhUhd9Frn`
  * **敏感目标与高危 API**：`Library/Keychains/login.keychain`、`Library/Application Support/Google/Chrome/Local State`、`/Library/Application Support/Firefox/`、`/Library/Safari/Extensions`；调用 `SecKeychainFindGenericPassword`、`SecKeychainItemCopyContent`、`SecKeychainSearchCopyNext`、`sqlite3_open`/`sqlite3_exec`、`NSTask`/`system`
  * **SHA-256 哈希**：
    * 主载荷 `FkCodec`：`979c6de81cc0f4e0a770f720ab82e8c727a2d422fe6179684b239fe0dc28d86c`
    * 归档 ZIP：`f757413fd6aa9a6d9c1cf4b724f5c7f94277e8c74c11296a065afb7e7ccad97c`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.FkCodec_979c6de81cc0_FkCodec (Codecm, Vinstaller).zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.FkCodec_979c6de81cc0f4e0.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页“缺少视频解码器”诱骗下载假安装器

* **行为序列与强迫交互**：
  1. 根据原档案对 `OSX.FkCodec` 投递链的记录，视频或软件下载站点向受害者提示当前缺少视频解码器（Codec），诱导用户下载并打开 `FkCodec`（`Codecm` / `Vinstaller` / `FkCodec.dmg`）安装包。
  2. 受害者双击运行安装器后，进入伪装安装流程。
* **真实诱骗原话 / 界面文案**：原文未披露网页端及安装器窗口内的逐字诱导文案（静态二进制字符串未直接包含前端网页或弹窗提示全文）。

#### 阶段 2：有效 Apple Developer ID 签名绕过 Gatekeeper 初检

* **行为序列与强迫交互**：
  1. `FkCodec` 主程序持有真实有效的 `Developer ID Application: Sol Bernstain (5HTRL6T4WS)` 代码签名（`signing_id = mac.installer.mac-installer`）。
  2. 借助该有效开发者证书，载荷得以直接通过 macOS Gatekeeper 的首次签名校验，避免系统弹出“无法验证开发者”拦截阻断，降低受害者戒心。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术（系统信任机制绕过）。

#### 阶段 3：钥匙串凭据接口调用与 Chrome/Safari/Firefox 浏览器数据读取及扩展篡改

* **行为序列与强迫交互**：
  1. 二进制链接 `/System/Library/Frameworks/Security.framework`，引入 `Library/Keychains/login.keychain` 路径并导入 `_SecKeychainOpen`、`_SecKeychainSearchCreateFromAttributes`、`_SecKeychainSearchCopyNext`、`_SecKeychainFindGenericPassword`、`_SecKeychainItemCopyContent` 及 `do_password_item_save` 等全套钥匙串访问与写入符号。
  2. 调用 `_sqlite3_open` 与 `_sqlite3_exec` 访问浏览器数据库，并利用 `ZipArchive` 组件（`CreateZipFile2:Password:` / `UnzipOpenFile:Password:`）与 `subpathsOfDirectoryAtPath:error:` 处理本地文件与加密压缩归档。
  3. 同步加载内置的 `CChromeExtension.mm`、`Safari.mm` 与 `CFFExtension` 模块，读取 `Google/Chrome/Local State` 并调用 `installExtensionChrome`、`addExtensionToPrefs`、`AddSafariExtensionPlist`、`InstallFFExtensionProfile`、`UpdateFFPrefs` 修改 Chrome、Safari 与 Firefox 扩展及配置以实施流量劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（纯后台应用逻辑执行，二进制内未发现仿冒系统密码输入窗口文案）。

#### 阶段 4：明文 HTTP 回连与下载安装二阶段 Genieo 载荷

* **行为序列与强迫交互**：
  1. 载荷内嵌伪装 Firefox 29.0 的 `User-Agent` 字符串，通过 HTTP 请求外联跟踪与劫持节点 `hxxp://setcanadagreaukt[.]info/?dp=hj8HDMr4rShEDetIAfqOhfs0pjU4rTrMhe8KDe90rHkMCzt7ofqZDMlLBM8ZgGhUhd9Frn` 与 `hxxp://websearch[.]searchitwell[.]info`。
  2. 从 `hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg` 下载二阶段 Genieo 广告/流量劫持安装镜像至 `/tmp/download/InstallGenieo.dmg`，并借助 `_NSTask`、`_system` 与 `InstallDMG` 流程完成联动落地。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **有效 Apple 开发者签名与二进制结构锚点（实样 `1,115,952` 字节）**：
  * 64 位 `x86_64` Mach-O `MH_EXECUTE`（`ncmds=23`），携带完整 Apple 签发证书链：
    ```text
    Developer ID Application: Sol Bernstain (5HTRL6T4WS)
    signing_id: mac.installer.mac-installer
    Apple CA URLs: hxxp://ocsp[.]apple[.]com/ocsp-devid010, hxxp://crl[.]apple[.]com/root[.]crl0
    ```
* **钥匙串 API、浏览器扩展篡改及压缩打包符号**：
  * 从 Mach-O 导入表与 Objective-C/C++ 符号段直接提取出核心窃密、扩展注入与归档能力（来自工程 `Install.mm`、`Safari.mm`、`CChromeExtension.mm`）：
    ```text
    // Keychain 读写与 SQLite 操作符号
    @_SecKeychainOpen
    @_SecKeychainSearchCreateFromAttributes
    @_SecKeychainSearchCopyNext
    @_SecKeychainFindGenericPassword
    @_SecKeychainItemCopyContent
    @_SecKeychainItemCreateFromContent
    @_SecKeychainItemDelete
    __Z13keychain_openPKc
    __Z21do_password_item_saveP24OpaqueSecKeychainItemRefPKc
    _sqlite3_open    _sqlite3_exec    _NSTask    _system

    // 三大浏览器配置/扩展篡改函数
    installExtensionChrome / addExtensionToPrefs / getChromeProfilePath
    InstallSFEx / AddSafariExtensionPlist / GetSafariExtensionPlist
    InstallFFExtensionProfile / UpdateFFPrefs / AddExtensionDataToInstallCache

    // 加密压缩组件
    -[ZipArchive CreateZipFile2:Password:]
    -[ZipArchive UnzipOpenFile:Password:]
    ```
* **路径目标与二阶段下载明文 URL 锚点**：
  ```text
  Library/Keychains/login.keychain
  Library/Application Support/Google/Chrome/Local State
  /Library/Application Support/Firefox/
  /Library/Safari/Extensions
  /tmp/download/InstallGenieo.dmg
  hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg
  hxxp://websearch[.]searchitwell[.]info
  hxxp://setcanadagreaukt[.]info/?dp=hj8HDMr4rShEDetIAfqOhfs0pjU4rTrMhe8KDe90rHkMCzt7ofqZDMlLBM8ZgGhUhd9Frn
  ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部抓取网页报告（本档案依据原样本分析档案及本地落盘实样静态核验整理；归档内附 `FkCodec (Codecm, Vinstaller)/readme.txt` 记录参考页面 `thesafemac.com/osxfkcodec-a-in-action/`）。
* **真实下载样本**：
  * 来源池：`Objective-See` 归档样本集（`FkCodec (Codecm, Vinstaller).zip`）
  * 主载荷 `FkCodec` SHA-256：`979c6de81cc0f4e0a770f720ab82e8c727a2d422fe6179684b239fe0dc28d86c`（归档 ZIP SHA-256：`f757413fd6aa9a6d9c1cf4b724f5c7f94277e8c74c11296a065afb7e7ccad97c`）
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/OSX.FkCodec_979c6de81cc0_FkCodec (Codecm, Vinstaller).zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/OSX.FkCodec_979c6de81cc0f4e0.bin`
