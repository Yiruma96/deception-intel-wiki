# [sample] macOS MacVX（c0a0c4ca）：伪装浏览器插件安装向导 DMG 窃取钥匙串并劫持 Safari/Chrome 扩展实样剖析

* **攻击类型**：高危权限诱导 · macOS 伪装软件/浏览器插件安装向导 DMG 滥用商业开发者签名信任、窃取钥匙串并篡改浏览器扩展与主页流量
* **活跃时间与地区**：收录于 Objective-See 本地恶意样本库（关联 Crossrider / Genieo 浏览器劫持生态）· 全球范围；单包 DMG 体积 `461,221` 字节（解压后 `1,796,096` 字节），未披露具体感染规模或涉案总金额。
* **涉事软件与样本**：
  * **恶意家族与载体**：`MacVX` / `MacVX.dmg`（`461,221` 字节）、内层安装器 `mac.installer`（`CFBundleIdentifier = mac.installer.mac-installer`，`CFBundleExecutable = mac.installer`）
  * **代码签名证书 / TeamID**：`Developer ID Application: Vali Aurel (N2ZYT6297L)`
  * **外链投递与二阶段下载源**：`hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg`、`hxxp://downloadbooxl[.]com/ngp/`、`hxxp://setcanadagreaukt[.]info/?dp=...`、`hxxp://www[.]winimage[.]com/zLibDll`
  * **涉及高危路径与目标**：`Library/Keychains/login[.]keychain`、`/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions`、`Safari Extensions List`、`Library/Application Support/Google/Chrome/Local State`
  * **实样 SHA-256**：`c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81`（归档包 SHA-256：`79c01de3df7cb50edf4f860da57e881ac8871dc885b87a459f031fdf6a5b0c6b`）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacVX_c0a0c4ca87d1_MacVX.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacVX_c0a0c4ca87d1f6b4.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页端假借插件/更新弹窗诱骗下载安装镜像

* **行为序列与强迫交互**：
  1. 在浏览器劫持安装器投递链中，受害者浏览网页时常遭遇伪造的 Adobe Flash Player 或视频解码/浏览器插件过期升级弹窗，提示插件缺少安全更新或需安装组件才能继续播放。
  2. 受害者点击更新或下载按钮后，浏览器下发封装为安装向导的 `MacVX.dmg`（`461,221` 字节）。
* **真实诱骗原话 / 界面文案**：

> **【同系列网页伪造插件更新弹窗参照文案】**
> * `"\"Adobe Flash Player\" is out-of-date — The version of this plug-in on your computer doesn't include the latest security updates. Flash cannot be used until you download an update from Adobe."`（「Adobe Flash Player」已过期——您计算机上的此插件版本未包含最新安全更新。在您从 Adobe 下载更新之前无法使用 Flash。）
> * `"Flash Player Update — Install latest version of Adobe Flash Player in order to continue watching."`（Flash Player 更新——安装最新版 Adobe Flash Player 以继续观看。）
>
> **【同族安装向导转述话术】**
> * 以「浏览器插件/软件安装向导」外观引导用户操作，提示「点击 Install 以启用插件」「需要授权浏览器扩展并接受配置变更才能继续」「必须安装后才能正常浏览」，提供 `Install` / `Continue` 等前进按钮。

![阶段 1 实景（同系列实验室参照）：网页弹出伪造 Adobe Flash Player 过期更新弹窗与右下角 REQUIRED 更新横幅，诱骗用户点击下载恶意 DMG 安装器](../../assets/samples/macos/ref_lab_objsee_flash_dmg_lure.png)

#### 阶段 2：挂载 DMG 滥用 Developer ID 签名信任或引导放行

* **行为序列与强迫交互**：
  1. 受害者挂载 `MacVX.dmg`（卷宗内建定制背景图 `has_bg_image=true`，营造正规安装向导观感）并启动内层安装程序 `mac.installer`。
  2. 该安装器携带商业开发者证书 `Developer ID Application: Vali Aurel (N2ZYT6297L)`，借已签名安装程序身份降低 Gatekeeper 拦截戒心；若证书被吊销或受版本策略阻断，则引导用户通过「隐私与安全性 → 仍要打开」完成人工放行。
* **真实诱骗原话 / 界面文案**：

> **【macOS Gatekeeper 系统阻断弹窗参照文案（触发人工放行场景）】**
> * `"\"Example App\" Not Opened — Apple could not verify \"Example App\" is free of malware that may harm your Mac or compromise your privacy."`（无法打开「Example App」——Apple 无法验证「Example App」是否包含可能损害您的 Mac 或泄露隐私的恶意软件。）

![阶段 2 实景 1（macOS 官方 Gatekeeper 阻断框参照）：未通过验证或未公证安装包触发 Not Opened 安全警告](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景 2（macOS 官方系统设置放行界面参照）：诱导进入「隐私与安全性」点击「Open Anyway（仍要打开）」完成安装程序放行](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：安装后脚本自启、读取 Keychain 与操作浏览器数据库

* **行为序列与强迫交互**：
  1. 安装后附带的 shell 脚本通过 `ps xc|fgrep "${APPNAME}"` 检测进程是否存活，未运行则以 `/task` 参数重新拉起（`open -a "${APPNAME}" --args /task`）。
  2. 主载荷调用 Security 钥匙串 API（`SecKeychainFindGenericPassword`、`SecKeychainItemCopyContent` 等）读取、新增或删除 `Library/Keychains/login[.]keychain` 凭据项，并通过 `sqlite3` 直接读写浏览器配置数据库及 `Google/Chrome/Local State`，同时调用带密码解压接口释放内置载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：Safari/Chrome 扩展注入与 Genieo 二次下发劫持流量

* **行为序列与强迫交互**：
  1. 程序向 `/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions` 与 `Safari Extensions List` 写入商店外恶意浏览器扩展，并篡改 Chrome `Local State` 配置。
  2. 同时外链 `hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg` 及 `downloadbooxl[.]com`、`setcanadagreaukt[.]info` 等广告域名，完成二次安装与长期主页/搜索流量劫持、广告注入。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 容器、Bundle 与签名信息**：
  * `MacVX.dmg`（`461,221` 字节），UDIF 块类型 `0x2`、`0x80000005`、`0xffffffff`，解压后 `1,796,096` 字节，卷宗含内建背景图（`has_bg_image=true`）。
  * 内层 `Info.plist`：`CFBundleIdentifier = mac.installer.mac-installer`、`CFBundleName = mac.installer`、`CFBundleExecutable = mac.installer`、`LSMinimumSystemVersion = 10.7`。
  * 实测代码签名证书：`Developer ID Application: Vali Aurel (N2ZYT6297L)`。
* **安装后进程判活与 `/task` 常驻重启脚本**：
  ```bash
  ps xc|fgrep "${APPNAME}" > /dev/null && exit 0
  open -a "${APPNAME}" --args /task
  ```
* **Mach-O 核心导入符号与 ObjC 方法**：
  * **钥匙串读取、写入与删除**：`_SecKeychainFindGenericPassword`、`_SecKeychainItemCopyContent`、`_SecKeychainItemCreateFromContent`、`_SecKeychainItemDelete`、`__Z13keychain_openPKc`、`__Z21do_password_item_saveP24OpaqueSecKeychainItemRefPKc`
  * **命令执行、SQLite 库操纵与加密解压**：`_NSTask`、`_system`、`_sqlite3_open`、`_sqlite3_exec`、`_sysctl`、`_dlopen`、`_zipOpenNewFileInZip3`、`-[ZipArchive UnzipOpenFile:Password:]`
* **敏感路径与远端下载 IOC**：
  * **浏览器与钥匙串路径**：`/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions`、`Safari Extensions List`、`Library/Application Support/Google/Chrome/Local State`、`Library/Keychains/login[.]keychain`
  * **外链 URL**：`hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg`、`hxxp://downloadbooxl[.]com/ngp/`、`hxxp://setcanadagreaukt[.]info/?dp=...`、`hxxp://www[.]winimage[.]com/zLibDll`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为基于本地持久化实样的静态逆向剖析档案（无新增外部网页报道链接；关联父事件见 [Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案](../../%5B%E9%AB%98%E5%8D%B1%E6%9D%83%E9%99%90%E8%AF%B1%E5%AF%BC%5D%20Permission%20Inducement/macOS/02_%E7%B3%BB%E7%BB%9F%E9%85%8D%E7%BD%AE%E6%8F%8F%E8%BF%B0%E6%96%87%E4%BB%B6%E4%B8%8E%E6%A0%B9%E8%AF%81%E4%B9%A6%E8%AF%B1%E9%AA%97%E6%8E%88%E6%9D%83/%E7%94%9F%E4%BA%A7%E5%8A%9B%E5%B7%A5%E5%85%B7%E4%B8%8E%E7%A0%B4%E8%A7%A3%E5%AE%89%E8%A3%85%E5%99%A8/%5B%E4%BA%8B%E4%BB%B6%5D%20Crossrider%E5%8F%98%E7%A7%8D%E4%BC%AA%E8%A3%85%E8%BD%AF%E4%BB%B6%E5%AE%89%E8%A3%85%E5%90%91%E5%AF%BC%E8%AF%B1%E5%AF%BCmacOS%E7%94%A8%E6%88%B7%E5%AE%89%E8%A3%85%E6%81%B6%E6%84%8F%E9%85%8D%E7%BD%AE%E6%8F%8F%E8%BF%B0%E6%96%87%E4%BB%B6%E5%BC%BA%E5%88%B6%E9%94%81%E5%AE%9A%E6%B5%8F%E8%A7%88%E5%99%A8%E4%B8%BB%E9%A1%B5%E6%B5%81%E9%87%8F%E6%A1%88.md)）。
* **真实下载样本**：
  * 来源池：Objective-See 本地恶意样本库（`ObjectiveSee_Local`）
  * 实样 SHA-256：`c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81`（归档 SHA-256：`79c01de3df7cb50edf4f860da57e881ac8871dc885b87a459f031fdf6a5b0c6b`）
  * 本地总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacVX_c0a0c4ca87d1_MacVX.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacVX_c0a0c4ca87d1f6b4.dmg`
