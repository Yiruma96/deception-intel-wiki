# [sample] macOS_Spigot_Spigot_FileZ_8fc36d2d（Spigot 家族伪装 FileZilla 安装器侧载绕过 Gatekeeper 实样）

* **攻击类型**：高危权限诱导 · 假冒常用工具/浏览器升级组件挂载镜像或安装器诱导绕过 Gatekeeper 侧载拦截
* **活跃时间与地区**：Objective-See 公开归档样本（具体捕获时间与地区未披露） · 面向 macOS 桌面端用户 · 单个内层可执行载荷体积 `289,856` 字节
* **涉事软件与样本**：
  * **伪装应用 / 可执行体名**：`Spigot_FileZilla-Installer.app_Contents_MacOS_FileZilla-Installer`（伪装开源 FTP 客户端 `FileZilla` 安装器，位于 `.app/Contents/MacOS/FileZilla-Installer`）
  * **恶意家族**：`Spigot`
  * **签名状态**：未通过 Apple 公证（触发 Gatekeeper 未签名/未公证侧载拦截）
  * **样本 SHA-256**：`8fc36d2df14614eab4f4b97964f863cd42f5d6eebf2f27d2dbfc435459c97cd7`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Spigot_8fc36d2df146_Spigot.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Spigot_8fc36d2df14614ea.app_Contents_MacOS_FileZilla-Installer`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒工具/组件升级诱导下载与打开安装器

* **行为序列与强迫交互**：
  1. 攻击者借浏览器升级提示、网络插件安装或常用软件安装包名义诱导用户下载 `Spigot` 分发包（本实样内层伪装为 `FileZilla-Installer.app`）。
  2. 用户下载并打开伪装品牌的 DMG 挂载窗口或安装器入口，准备执行常规软件安装流程。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 挂载窗口或安装向导呈现品牌更新、软件安装引导图文（具体逐字文案因内层字符串加密或封装于压缩块内，未在静态层直接提取）。

![阶段 1 实景（同序列参考图）：浏览器在乱码网页上弹出伪造「System font required」组件升级弹窗，含 Skip 与 Download font 按钮，诱导用户下载运行伪装更新包](../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：Gatekeeper 拦截与「右键打开 / 仍要打开」绕过引导

* **行为序列与强迫交互**：
  1. 由于伪装安装包未取得 Apple 官方公证，用户在首次双击打开时触发 macOS Gatekeeper 安全阻断（弹出 `Not Opened` 类系统警告框，提示 Apple 无法验证其不含恶意软件）。
  2. 挂载窗口背景图或安装向导界面通过图文方式指导用户使用「右键点击打开」或在系统设置「隐私与安全性」中点击「仍要打开」，主动绕过 macOS 未公证侧载防线。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 安装引导图文指示用户执行「右键点击打开 / 仍要打开」以绕过系统未签名侧载拦截。

![阶段 2 实景（系统拦截态参照）：macOS Gatekeeper「Not Opened」警告框，提示无法验证应用是否安全并默认突出 Move to Trash 按钮](../../assets/samples/macos/ref_official_apple_not_opened_alert.png)

![阶段 2 实景（系统放行态参照）：macOS 系统设置「隐私与安全性」面板显示应用被阻止记录与「Open Anyway（仍要打开）」放行按钮](../../assets/samples/macos/ref_official_apple_privacy_security_pane.png)

#### 阶段 3：用户放行并启动内层恶意主载荷

* **行为序列与强迫交互**：
  1. 用户按引导操作在系统设置或右键菜单中确认放行后，系统启动内层二进制载荷 `FileZilla-Installer`（体积 `289,856` 字节）。
  2. 主载荷在用户授权运行后接管后续执行流程（具体运行期弹窗交互与后继负载行为需在动态运行态捕获）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **载荷形态与容器结构**：本地解包落盘实体为 `Spigot_FileZilla-Installer.app_Contents_MacOS_FileZilla-Installer`，字节大小 `289,856` 字节，SHA-256 核验为 `8fc36d2df14614eab4f4b97964f863cd42f5d6eebf2f27d2dbfc435459c97cd7`。
* **字符串对抗与静态边界**：该样本的界面与权限相关明文字符串经过编译期加密或封装处理（部分同家族结构封装于 UDIF 压缩块内），静态分析未直接暴露明文弹窗句子，相关 UI 文本与控件树交互需结合运行期页面状态捕获。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本档案基于 Objective-See 本地归档样本静态剖析整理）。
* **真实下载样本**：
  * **样本来源池**：`local_macos_datasets_verified`（Objective-See 公开恶意样本集 `Spigot.zip`）
  * **样本 SHA-256**：`8fc36d2df14614eab4f4b97964f863cd42f5d6eebf2f27d2dbfc435459c97cd7`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Spigot_8fc36d2df146_Spigot.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/Spigot_8fc36d2df14614ea.app_Contents_MacOS_FileZilla-Installer`
    * 辅助解包留存：`corpus/samples/unpacked/extra_ce6457e4f63821af/Spigot_FileZilla-Installer.app_Contents_MacOS_FileZilla-Installer`
