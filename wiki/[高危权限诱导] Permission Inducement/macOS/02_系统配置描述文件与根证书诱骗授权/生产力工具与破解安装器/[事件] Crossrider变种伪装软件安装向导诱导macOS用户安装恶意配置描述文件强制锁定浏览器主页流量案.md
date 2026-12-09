# [事件] Crossrider变种伪装软件安装向导诱导macOS用户安装恶意配置描述文件强制锁定浏览器主页流量案

* **攻击类型**：高危权限诱导 · macOS 广告软件与企业配置描述文件（Configuration Profile）滥用型持久化浏览器劫持，伪装 Adobe Flash Player 安装向导诱导用户运行安装器，同时捆绑 PUP 释放、Siri 语音虚假告警与写入系统级配置描述文件以锁定 Safari / Chrome 主页
* **活跃时间与地区**：2018 年 4 月披露（Malwarebytes Labs 于 2018 年 4 月曝光该新变种） · 面向全球 macOS 用户 · 原文披露：Crossrider 关联的 `chumsearch[.]com` 活动是 macOS 端传播最广的广告软件战役之一，在 Malwarebytes for Mac 的所有广告软件家族检出量中仅次于 Genieo
* **涉事软件与样本**：
  * **恶意家族**：Crossrider（macOS 广告与浏览器劫持变种）；关联本地实测同源生态样本 `MacVX`（`mac.installer.mac-installer`）
  * **伪装载体与捆绑组件**：虚假 `Adobe Flash Player` 安装包（卷标 `Install`）；同步释放 `Advanced Mac Cleaner`（PCVARK）并在劫持搜索页推广 `MacKeeper`（Kromtech）
  * **恶意配置描述文件标识**：`com.myshopcoupon.www`（写入 macOS“系统偏好设置 → 描述文件”，但标识符在图形界面默认不可见，需滚动详情核对 `chumsearch[.]com` 引用）
  * **劫持域名**：`chumsearch[.]com`（Safari 实测锁定地址为 `https://www.chumsearch.com/sear...`）
  * **本地实测关联样本（`MacVX.dmg`）**：SHA-256 `c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81`，体积 `461,221` 字节（解压后 `1,796,096` 字节），含签名证书 `Developer ID Application: Vali Aurel (N2ZYT6297L)`，内部可执行 Bundle `mac.installer`（Bundle ID `mac.installer.mac-installer`），外链 `download[.]genieo[.]com` 等（归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacVX_c0a0c4ca87d1_MacVX.zip` 与 `payloads/MacVX_c0a0c4ca87d1f6b4.dmg`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：网页弹窗伪造 Adobe Flash Player 过期更新引流

* **行为序列与强迫交互**：
  1. 受害者在浏览网页时遭遇伪造的“Adobe Flash Player 需要更新”欺骗性提示，诱导用户点击下载伪装的 macOS 安装映像文件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页向 macOS 访客弹窗宣称其浏览器中的 Adobe Flash Player 需要更新（`"telling you that Adobe Flash Player needs to be updated"`），引导下载运行虚假安装器。

#### 阶段 2：挂载伪装 Flash 安装向导 DMG 诱导启动安装流程

* **行为序列与强迫交互**：
  1. 受害者下载并挂载磁盘映像（卷标显示为 `Install`），窗口背景呈现大号诱导文案及仿 Adobe Flash 的暗红白 `f` 盒装软件图标。
  2. 用户双击 `Install` 图标启动与常规 Mac 软件安装器高度相似的引导向导，降低防范心理并继续执行安装授权步骤。
* **真实诱骗原话 / 界面文案**：

> **【伪装 DMG 安装器窗口原话】**
> * 窗口标题与引导语：`"Install"` / `"Double Click To Install"`（双击以安装）
> * 安装包图标名称：`"Install"`（配仿 Adobe Flash Player 的 `"f"` 字样暗红色立体盒图标）

![阶段 2 实景（报告原图）：Crossrider 变种伪装 Adobe Flash Player 的 macOS DMG 挂载安装窗口](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-23622ddf64_d8cd99dd.png)

#### 阶段 3：安装期并发释放捆绑清理软件、语音恐吓与植入配置描述文件

* **行为序列与强迫交互**：
  1. 在安装向导运行过程中，安装器不仅在系统中散布 Crossrider 常规广告组件，还静默释放一份 `Advanced Mac Cleaner`，后者随即调用 **Siri 语音** 主动播报“在您的系统中发现了问题”（实际上并不存在任何故障）以制造恐慌并推销付费清理服务。
  2. 与此同时，Safari 浏览器会可疑地突然弹出又迅速关闭；在用户视线之外，恶意程序将标识符为 `com.myshopcoupon.www` 的企业级 **配置描述文件（Configuration Profile）** 写入系统配置库，借原本专供企业 IT 管理员管控公司 Mac 设备的管理接口实现高权限策略持久化。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装期间释放的 `Advanced Mac Cleaner` 利用 Siri 语音向用户播报虚假告警，宣称“已在您的系统中发现问题”（`"commences to announce that it has found problems with your system using Siri’s voice"`）。

#### 阶段 4：策略级强制锁定 Safari 与 Chrome 主页且灰化设置开关

* **行为序列与强迫交互**：
  1. 恶意配置描述文件 `com.myshopcoupon.www` 生效后，系统强制要求 Safari 与 Chrome 浏览器在新建窗口与新建标签页时始终打开 `chumsearch[.]com`。
  2. 在 Safari“偏好设置 → 通用（General）”面板中，`Homepage` 输入框与下方的 `Set to Current Page` 按钮全部变为灰显禁用状态，用户无法通过浏览器常规设置修改或恢复主页。
  3. 即使用户事后手动清除了 `Advanced Mac Cleaner` 以及散布在系统各处的 Crossrider 文件，只要尚未在“系统偏好设置 → 描述文件（Profiles）”或终端删除该配置描述文件，浏览器主页仍会被持续锁死在 `chumsearch[.]com`（该域名页面同时投放 `MacKeeper` 等商业推广广告进行流量变现）。
* **真实诱骗原话 / 界面文案**：

> **【Safari 偏好设置界面锁定实态文案】**
> * `Safari opens with:` `A new window` / `New windows open with:` `Homepage` / `New tabs open with:` `Homepage`
> * `Homepage:` `https://www.chumsearch.com/sear`（输入框呈灰色只读锁定状态，下方 `"Set to Current Page"` 按钮同步灰化不可点击）

![阶段 4 实景（报告原图）：恶意配置描述文件生效后 Safari 通用设置主页被灰化锁定为 chumsearch.com](../../../../assets/report_screenshots/p1_perm/www-malwarebytes-com-23622ddf64_55bb3101.png)

---

### 真实样本静态逆向与代码对抗特征

* **Malwarebytes 披露的 macOS 配置描述文件检测与清除命令**：
  * Crossrider 变种利用 macOS 原生 `profiles` 机制写入标识符为 `com.myshopcoupon.www` 的恶意描述文件（该标识符在“系统偏好设置 → 描述文件”图形界面不直接显示，仅能在详情中查见 `chumsearch[.]com` 配置）。管理员排查与清除命令如下：
```bash
# macOS 10.12 及更早版本列出描述文件
sudo profiles -L
# macOS 10.13 及更新版本列出描述文件
sudo profiles list

# macOS 10.12 及更早版本移除恶意描述文件
sudo profiles -R -p com.myshopcoupon.www
# macOS 10.13 及更新版本移除恶意描述文件
sudo profiles remove -identifier com.myshopcoupon.www
```
* **本地实测关联样本 `MacVX.dmg`（SHA-256：`c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81`）静态逆向实证**：
  * **DMG 镜像与代码签名**：实样体积 `461,221` 字节，解包后共 `1,796,096` 字节（约 1.80 MB），开启内建背景图（`has_bg_image=true`），内含安装器应用 `mac.installer`（`CFBundleIdentifier` 为 `mac.installer.mac-installer`，`CFBundleExecutable` 为 `mac.installer`，`LSMinimumSystemVersion` 为 `10.7`）以及 1 个 Mach-O 可执行文件；实测检出有效开发者代码签名 `Developer ID Application: Vali Aurel (N2ZYT6297L)`。
  * **安装后保活 Shell 脚本**：DMG 内置脚本通过进程检查避免重复拉起，否则以 `/task` 参数重新启动主程序：
```bash
ps xc|fgrep "${APPNAME}" > /dev/null && exit 0
open -a "${APPNAME}" --args /task
```
  * **Mach-O 高危符号与控制目标**：二进制导入符号表命中 macOS 钥匙串读写与删除全套 API（`_SecKeychainFindGenericPassword`、`_SecKeychainItemCopyContent`、`_SecKeychainItemCreateFromContent`、`_SecKeychainItemDelete`、`__Z13keychain_openPKc`、`__Z21do_password_item_saveP24OpaqueSecKeychainItemRefPKc`）、命令执行（`_NSTask`、`_system`）、浏览器数据库操作（`_sqlite3_open`、`_sqlite3_exec`）与带密码解压归档（`-[ZipArchive UnzipOpenFile:Password:]`、`_zipOpenNewFileInZip3`）；明文字符串同时指向浏览器扩展与钥匙串路径（`/tmp/download/extension[.]safariextz`、`/Library/Safari/Extensions`、`Safari Extensions List`、`Library/Application Support/Google/Chrome/Local State`、`Library/Keychains/login[.]keychain`）及二次下载链（`hxxp://download[.]genieo[.]com/partner/webpic2/mac_release/live/InstallGenieo[.]dmg`、`hxxp://downloadbooxl[.]com/ngp/`、`hxxp://setcanadagreaukt[.]info/?dp=...`）。*(注：该本地 `MacVX.dmg` 实样字节层面证实浏览器扩展注入、钥匙串访问及 Genieo 安装器外链能力，未在静默字符串中直接包含 `com.myshopcoupon.www` 配置描述文件。) *

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Crossrider variant installs configuration profiles on Macs | Malwarebytes Labs](https://www.malwarebytes.com/blog/news/2018/04/new-crossrider-variant-installs-configuration-profiles-on-macs)
* **真实下载样本**：
  * `MacVX.dmg`（`mac.installer.mac-installer`）本地实样：SHA-256 `c0a0c4ca87d1f6b4be7f5f549fce531fbf0df871cc9f1eb38aa12a8273ad7e81`，归档路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/MacVX_c0a0c4ca87d1_MacVX.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/MacVX_c0a0c4ca87d1f6b4.dmg`
* [How to Remove Search Marquis Browser Hijacker on Mac](https://helpcenter.trendlife.com/en-us/article/tmka-11049)
* [Search Marquis & Search Baron Cleanup on macOS: Managed by Your Organization Profile Hijack](https://unicornplatform.com/blog/search-marquis-cleanup-on-macos-in-2026)
