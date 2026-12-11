# [sample] Atomic macOS Stealer (AMOS) / zoom.scpt（单按钮无取消假系统设置密码框死循环窃密实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 会议录屏助手伪装投递、AppleScript 单按钮无退出系统假密码框死循环索密、钥匙串与桌面加密钱包窃取
* **活跃时间与地区**：2024 年（MalwareBazaar 归档） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体受害人数与涉案总金额
* **涉事软件与样本**：伪装文件 `zoom.scpt`（`17,940` 字节明文 AppleScript，香农熵 `5.001`）；伪装弹窗身份 `System Preferences` / `Required App Helper`；恶意家族 `AtomicStealer`（`AMOS`）；已脱敏 C2 `hxxp://77[.]221[.]134[.]79:5000/joinsystem`；目标加密钱包 14 类（`Electrum`、`Coinomi`、`Exodus`、`Atomic`、`Wasabi`、`Monero`、`Bitcoin Core`、`Litecoin Core`、`Dash Core`、`Electrum-LTC`、`Electron Cash`、`Dogecoin Core`、`Trezor Suite`、`Binance`）；SHA-256 `3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_(AMOS)_3803279044bc_3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_(AMOS)_3803279044bccd2a.scpt`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装 Zoom 会议录屏组件投递与隐匿终端

* **行为序列与强迫交互**：
  1. 攻击者将 `AMOS` 恶意载荷伪装为视频会议录屏助手脚本 `zoom.scpt` 进行投递，利用用户对“会议软件需要录屏或麦克风/摄像头权限”的认知惯性降低防备。
  2. 受害者在 macOS 端打开执行 `zoom.scpt` 后，脚本由 `osascript` 解析运行，开头通过 `set release to true`、`set filegrabbers to true` 激活完整窃密分支，并立即执行 `tell window 1 of application "Terminal" to set visible to false` 隐藏终端窗口，避免受害者察觉命令行执行痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露前置下载页投递话术；音视频软件常规系统权限引导场景参见下方参照图。

![阶段 1 实景（同序列系统权限场景参照）：macOS 音视频应用常规权限说明引导（注：zoom.scpt 实际跳过系统 TCC 授权流程，直接弹出下阶段假密码框）](../../../../assets/samples/macos/ref_tcc_macos_screen_recording_guide.png)

#### 阶段 2：剥离取消键的 `System Preferences` 单按钮假密码框死循环索密

* **行为序列与强迫交互**：
  1. 脚本不触发系统 TCC 权限窗口，直接弹出标题冒充 `"System Preferences"` 的模态密码对话框，搭配系统警告图标（`with icon caution`）与隐藏密码字符输入字段（`with hidden answer`），以开始录制 Zoom 会议需要辅助组件授权为由索要本机管理员密码。
  2. 对话框通过 `buttons {"Continue"} default button "Continue"` 彻底剥离“Cancel（取消）”退出按钮，并配置 `giving up after 150`，即使用户置之不理也会在 150 秒超时后重新弹回前台。
  3. 用户提交密码后，`getpwd()` 中的 `repeat` 无限循环调用 `checkvalid(username, password_entered)`，经 macOS 本机目录服务认证接口 `dscl`（`authonly`）实时核验密码真伪；若输入假密码或空密码，则绝不退出循环并在原位重弹，直至拿到真实开机密码并记录至临时文件。
* **真实诱骗原话 / 界面文案**：

> **【`zoom.scpt` 假系统密码框逐字原话（提取自旧档案分析记录）】**
> * 弹窗标题：`"System Preferences"`（系统偏好设置）
> * 正文提示：`"Required App Helper.\nPlease enter the password to start recording Zoom Meeting."`（需要应用辅助程序。请输入密码以开始录制 Zoom 会议。）
> * 按钮文本：`"Continue"`（继续）（唯一按钮，无取消选项）
>
> **【同家族 AMOS 单按钮 `System Preferences` 假密码框实测文案（见图 2）】**
> * `"Required Application Helper. Please enter password for continue."`（需要应用程序辅助程序。请输入密码以继续。）

![阶段 2 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：执行 `zoom.scpt` 后直接弹出剥离取消键、仅含单一蓝色 `Continue` 按钮与系统警告图标的 `System Preferences` 假密码框并点击输入框聚焦](../../../../assets/samples/macos/3803279044bc_ai_step2b_focus.png)

![阶段 2 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：输入错误密码 `wrong123` 并回车提交后，`dscl authonly` 校验失败立即原位重弹完全相同的假密码框形成死循环](../../../../assets/samples/macos/3803279044bc_ai_step3_wrongpwd_loop.png)

#### 阶段 3：解锁钥匙串、递归搜刮浏览器凭据与 14 类钱包并外传

* **行为序列与强迫交互**：
  1. 拿到真实本机开机密码后，脚本尝试检索 Chrome Keychain 通用密码，并拷贝 `~/Library/Keychains/login.keychain-db`。
  2. 借助 AppleScript 自定义目录递归枚举函数（`isDirectory`、`FileName`、`BeforeFileName`）及 `do shell script` 调用 `/usr/bin/mdls`、`mkdir -p`、`cat`，批量复制 Chromium / Firefox 浏览器凭据、Apple Notes、桌面/文档/下载目录文件，以及 `Electrum`、`Coinomi`、`Exodus`、`Atomic`、`Wasabi`、`Monero`、`Bitcoin Core`、`Litecoin Core`、`Dash Core`、`Electrum-LTC`、`Electron Cash`、`Dogecoin Core`、`Trezor Suite`、`Binance` 共 14 类桌面加密钱包数据。
  3. 将收集到的所有敏感资产打包压缩后通过 `curl` 上传至攻击者 C2 端点（`hxxp://77[.]221[.]134[.]79:5000/joinsystem`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **明文 AppleScript 载体与头部特征**：`zoom.scpt` 体积 `17,940` 字节（香农熵 `5.001`），文件头 8 字节 magic 为 `73 65 74 20 72 65 6c 65`（ASCII `"set rele"`），证实头部即明文 AppleScript 源语句（`set release to true`），非全加密二进制。
* **实测明文提取的隐藏终端与文件搜集原语**：
  ```applescript
  tell window 1 of application "Terminal" to set visible to false
  ```
  ```applescript
  -- 探测文件大小、创建目录并复制目标敏感文件
  /usr/bin/mdls -name kMDItemFSSize -raw
  do shell script "mkdir -p ..."
  do shell script "cat " & quoted form of path_to_file & " > " & quoted form of path_as_save
  -- 自定义递归路径枚举函数
  on FileName
  on BeforeFileName
  on readwrite
  on isDirectory
  ```
* **假密码框与口令校验对抗特征**（载自旧档案中 `zoom.scpt` 交互逻辑与 AMOS 家族剖析）：
  * 剥离取消键与超时重弹原语：`buttons {"Continue"} default button "Continue"`、`with icon caution`、`with hidden answer`、`giving up after 150`。
  * 口令真伪校验循环：`getpwd()` 内 `repeat` 无限循环调用 `checkvalid(username, password_entered)`，通过 `dscl` `authonly` 验证本机口令真伪，彻底防堵输入假密码绕过弹窗的防御方式。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MalwareBazaar](https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218](https://bazaar.abuse.ch/sample/3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218)
  * SHA-256：`3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_(AMOS)_3803279044bc_3803279044bccd2aaa4ce2d71960ef60e5fa99ff159975cc506096ee2fec4218.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_(AMOS)_3803279044bccd2a.scpt`
