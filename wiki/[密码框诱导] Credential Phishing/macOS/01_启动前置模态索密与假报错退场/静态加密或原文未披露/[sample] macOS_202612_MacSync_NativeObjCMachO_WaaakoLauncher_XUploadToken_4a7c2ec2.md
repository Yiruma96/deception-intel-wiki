# [sample] macOS 2026-12 MacSync 原生 Objective-C Mach-O 启动器 waaakoinstaller_launcher（175 KB + X-Upload-Token 实样）

* **攻击类型**：密码框诱导（Credential Phishing） · macOS 安装器伪装投递（`com.kakao.installer.bld012`）、启动前置仿系统密码框索密、`/tmp` 隐藏文件暂存及 `curl` 外传窃密
* **活跃时间与地区**：2026 年 12 月 6 日（MalwareBazaar 实时捕获） · macOS 桌面平台（未限定特定地区） · 原旧档案未披露具体受害人数与涉案总金额
* **涉事软件与样本**：原始载荷 `waaakoinstaller_launcher_4a7c2ec21e4e.macho`（`175,624` 字节双架构 `x86_64`+`arm64` 原生 Objective-C Mach-O 启动器，`0xcafebabe`）；恶意家族 `MacSync`（`MacSync-Native-MachO`）；CodeDirectory 签名标识伪造为 `com.kakao.installer.bld012`（`adhoc=true`，无开发者证书链，无 entitlements）；通信队列与外传特征 `com.agent.http`、`com.agent.http.ops`、`X-Upload-Token`、`/tmp/.agent-curl.XXXXXX`、`/tmp/.agent-curl-body.XXXXXX`；SHA-256 `4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf`；样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-Native-MachO_4a7c2ec21e4e_4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-Native-MachO_4a7c2ec21e4e0827.macho`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒安装器投递、Ad-hoc 标识伪装与扩展属性混淆

* **行为序列与强迫交互**：
  1. 攻击者将 `MacSync` 原生 Objective-C Mach-O 启动器伪装为 `waaakoinstaller_launcher`（或结合 macOS 终端脚本链路在 `/tmp/.agent*` 落地）进行分发。
  2. 二进制在 `CodeDirectory` 中将签名标识（`signing_id`）伪造为 `com.kakao.installer.bld012`（Ad-hoc 签名，无真实证书链），企图冒充常用通讯软件安装器；同时内含 `_OBF_XATTR_PATH` 与 `_OBF_XATTR_BIN` 等混淆符号以隐藏扩展属性标记与二阶段载荷处理逻辑。
* **真实诱骗原话 / 界面文案**：原文与静态二进制均未直接披露前置下载页引导文案（仅在签名元数据中见 `com.kakao.installer.bld012` 安装器标识伪装）。

#### 阶段 2：启动前置模态假密码框索密与凭据获取

* **行为序列与强迫交互**：
  1. 受害者启动安装器后，在展现任何正常安装界面前，依据 `MacSync` 家族六阶段攻击链（参见 Huntress 对 `MacSync` 的逆向报告），恶意程序于前台弹出仿冒 macOS 系统认证的模态密码窗口，要求用户输入开机密码以继续安装或授权组件。
  2. 本样本在静态符号层面直接链接 `Security`、`CFNetwork`、`SystemConfiguration` 等系统框架并导入 `_OBJC_CLASS_$_NSTask`，具备在运行期派生进程弹出系统密码框或调用钥匙串接口的能力。
* **真实诱骗原话 / 界面文案**：本样本静态明文未直接提取到可直读的弹窗逐字文本；同家族前置 `System Preferences` 模态密码框实测界面文案参见下方参照图。

> **【同家族前置模态索密参照界面实景文案（见图 1）】**
> * 弹窗提示：`"System Preferences wants to make changes."`（系统偏好设置想要进行更改。）
> * 辅助说明：`"Type your password to allow this."`（键入您的密码以允许此操作。）
> * 输入框占位符与按钮：`"Password"`（密码） / `"OK"`（好）

![阶段 2 实景（同家族同行为序列参照）：灰色系统弹窗配橙色挂锁图标的 System Preferences 模态密码框](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：`/tmp` 隐藏文件暂存、`curl` 携带 `X-Upload-Token` 外传及假损坏退场掩护

* **行为序列与强迫交互**：
  1. 窃取钥匙串及浏览器等凭据数据（同家族多阶段链路含多层 Base64+Gzip 载荷解密及窃密/远控模块）后，程序借助 `/tmp/[.]agent-curl[.]XXXXXX` 与 `/tmp/[.]agent-curl-body[.]XXXXXX` 隐藏点文件暂存外传内容。
  2. 随后通过 `NSTask`（`setStandardError:`）派生 `/usr/bin/curl` 子进程，或经 Objective-C HTTP 原语（`setHTTPBody:`、`setHTTPMethod:`、`cos_http_request`、`_fetch_url_https`）配合定制通信队列 `com.agent.http` / `com.agent.http.ops` 及鉴权请求头 `X-Upload-Token` 将数据回传至 C2 服务器，并在结束后清理临时隐藏文件。
  3. 在同类前端欺骗流程中，窃密与外传完成后可于前台弹出伪造的“应用已损坏、建议推出磁盘映像”提示框，掩盖后台窃密行为并诱导受害者清理安装载体。
* **真实诱骗原话 / 界面文案**：本样本二进制未明文披露退场报错弹窗文字；同行为序列退场掩护报错窗实景文案参见下方参照图。

> **【同行为序列退场掩护参照界面实景文案（见图 2）】**
> * 报错主标题：`"“TinkaOTP” is damaged and can't be opened. You should eject the disk image."`（“TinkaOTP”已损坏，无法打开。您应该推出磁盘映像。）
> * 辅助说明：`"This item is on the disk image “TinkaOTP.dmg”. Chrome downloaded this disk image today at 8:27 AM from www.virustotal.com."`（此项目位于磁盘映像“TinkaOTP.dmg”上。Chrome 于今天上午 8:27 从 www.virustotal.com 下载了此磁盘映像。）
> * 按钮选项：`"Eject Disk Image"`（推出磁盘映像） / `"Cancel"`（取消）

![阶段 3 实景（同行为序列参照）：伪造应用损坏与建议推出磁盘映像的系统警告尾窗](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 架构与签名特征**：双架构（`x86_64` + `arm64`）原生 Objective-C Mach-O（`0xcafebabe`，`175,624` 字节），与此前捕获的 `MacSync` `.dmg` 镜像及 `.zsh` 云端流式脚本共同构成该家族三类投递载体。`CodeDirectory` 显示 `signing_id=com.kakao.installer.bld012`、`adhoc=true`，无真实苹果开发者证书链与 entitlements。
* **实测通信、暂存与扩展属性符号链**：
  * 动态链接 `/usr/lib/libobjc.A.dylib` 及 `CFNetwork`、`CoreFoundation`、`Foundation`、`Security`、`SystemConfiguration` 系统框架。
  * 导入 `_OBJC_CLASS_$_NSTask` 与 `setStandardError:` 接管子进程标准错误输出，并包含混淆符号 `_OBF_XATTR_PATH`、` _OBF_XATTR_BIN`。
  * 二进制明文直接检出子进程与隐藏暂存路径、队列名及 HTTP 原语：
    ```text
    /usr/bin/curl
    /tmp/[.]agent-curl[.]XXXXXX
    /tmp/[.]agent-curl-body[.]XXXXXX
    com[.]agent[.]http
    com[.]agent[.]http[.]ops
    X-Upload-Token
    cos_http_request
    _fetch_url_https
    setHTTPBody: / setHTTPMethod: / NSHTTPURLResponse
    ```
* **静态可验证边界说明**：本地二进制直接证实双架构 ObjC 启动器形态、伪装 Kakao 的 Ad-hoc 签名、`NSTask` 调用 `/usr/bin/curl`、`/tmp/.agent-curl*` 隐藏文件暂存及 `X-Upload-Token` 外传头；但 C2 域名未以明文 URL 出现，且假密码框逐字文案与自绘/弹窗渲染形态未在静态明文中直出，系结合 `MacSync` 同家族公开逆向结论补全交互阶段。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress — Reverse Engineering the Six Stages of MacSync Stealer and RAT](https://www.huntress.com/blog/reverse-engineering-the-six-stages-of-macsync-stealer-and-rat)
  * [MalwareBazaar 样本归档（waaakoinstaller_launcher_4a7c2ec21e4e.macho）](https://bazaar.abuse.ch/sample/4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf)
* **真实下载样本**：
  * MalwareBazaar 样本页：[https://bazaar.abuse.ch/sample/4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf](https://bazaar.abuse.ch/sample/4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf)
  * SHA-256：`4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync-Native-MachO_4a7c2ec21e4e_4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync-Native-MachO_4a7c2ec21e4e0827.macho`
  * 本地归档实样路径：`corpus/samples/unpacked/4a7c2ec21e4e0827/4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf.macho`、`corpus/samples/raw/4a7c2ec21e4e0827/4a7c2ec21e4e08273cb9e5bcdbf1e7705e0c4de150251c87d3194a7f1f297baf.zip`
