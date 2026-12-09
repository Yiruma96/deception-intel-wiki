# [sample] Windows TA577 / Pikabot 伪造数字签名脚本 Noteac.js（// SIG // 假签与多站点冗余投递实样 · 74b1ea0f）

* **攻击类型**：其他用户行为诱骗（恶意脚本附件投递与伪造 Authenticode 签名块规避 / Script Loader & Forged Signature Evasion）
* **活跃时间与地区**：2023-12-22 首次捕获（MalwareBazaar 归档；脚本尾部伪造签名时间戳为 `2023-12-22T09:44:56Z`） · 面向企业 Windows 桌面终端；样本内置 5 个土耳其及墨西哥失陷/恶意域名用于载荷托管，公开档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * **原始交付文件名**：`Noteac.js`（Windows WSH JScript 脚本，实测 `66,245` 字节）
  * **威胁团伙与恶意家族**：`TA577` / `Pikabot`
  * **远程载荷托管端点（已去活）**：`hxxps://kartvizitfiyatlari[.]com/rLhb/`、`hxxps://mexicopostalcode[.]com/51h6Kn/`、`hxxps://adanacamasiryikama[.]com/BDs19Ul/`、`hxxps://adanacigkoftesiparis[.]com/ViUbB/`、`hxxps://ucakbiletsorgulama[.]com/U14/`
  * **静态特征组件与伪签名信息**：`_0x23fe` 十六进制索引字符串数组、`ActiveXObject`、`WScript.Shell`、`curl`、`rundll32`、本地落地路径 `%SYSTEMDRIVE%\Gofkvlgdigt\Ekfgihcifmv\Ikfigkvosjr.dll`（导出入口 `Enter`）；尾部 `// SIG //` 注释块包含 `SSL.com Timestamping Issuing RSA CA R1` 证书标识
  * **SHA-256**：`74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA577_(Pikabot)_74b1ea0f99da_74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA577_(Pikabot)_74b1ea0f99dac356.js`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借邮件会话劫持投递伪造数字签名块的 JScript 附件

* **行为序列与强迫交互**：
  1. 依据原档案记录，`TA577` 团伙通过劫持受害者往来邮件会话线程投递名为 `Noteac.js` 的 JScript 附件（66,245 字节）。
  2. 为规避仅校验签名标记是否存在而未调用系统 `WinVerifyTrust` 验签的静态规则，脚本尾部附加长达 207 行的 `// SIG //` 伪造 Authenticode 签名块。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文对话（文件层面以 `"Noteac.js"` 命名配合尾部伪签名块降低警惕）。

#### 阶段 2：双击触发 `wscript.exe` 解码混淆数组并轮询多座远程站点

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Noteac.js` 后，Windows 脚本宿主（`wscript.exe`）解析 `_0x23fe` 字符串表并执行多层解码逻辑。
  2. 脚本依次枚举硬编码的 5 个远程 URL 端点（涵盖多个疑似失陷的土耳其、墨西哥商业站点），通过 `WScript.Shell` 创建本地工作目录并调用 `curl` 拉取远端二进制载荷，以实现单点下线后的冗余投递。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（脚本无任何弹窗或权限请求 UI）。

#### 阶段 3：调用 `rundll32` 延迟激活落盘 DLL 载荷

* **行为序列与强迫交互**：
  1. 远端载荷被保存至 `%SYSTEMDRIVE%\Gofkvlgdigt\Ekfgihcifmv\Ikfigkvosjr.dll`。
  2. 随后脚本通过命令行延迟等待并调用 `rundll32` 加载执行该 DLL 的 `Enter` 导出函数（注：本地归档实样为首跳下载脚本，远端 DLL 本体未包含在本地实样内）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`Pikabot` 初始访问驻留与后渗透接入

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 家族情报，激活后的 `Pikabot` 载荷建立企业内网初始访问通道并窃取终端与网络凭据，为后续勒索软件攻击提供入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **混淆数组与冗余下载架构（提取自本地实样 `74b1ea0f...js`，66,245 字节）**：
  * **数组混淆与多层解码**：头部定义 `var _0x23fe = [...]` 十六进制索引数组，内含控制流平坦化分派字符串（如 `'4|2|0|5|3|1'`）与 5 个远程载荷目录 URL，后续通过嵌套解码函数在运行期拼接出创建目录、下载及延迟加载命令。
  * **伪造 Authenticode 签名块**：自字符偏移 48,000 起连续附带 207 行 `// SIG //` Base64 注释块，内嵌 `SSL.com Timestamping Issuing RSA CA R1` 时间戳签发结构并以 `// End signature block` 收尾，旨在欺骗轻量级静态签名标记识别器。
* **非功能性结构摘要与防御缓解**：

```text
String Table Header : var _0x23fe = [ ..., 'https://kartvizitfiyatlari[.]com/rLhb/', ... ]; (5 redundant URLs)
Execution Abstract  : WScript.Shell.Run -> mkdir staging_dir & curl <remote_url> -> timeout & rundll32 <dll>,Enter
Forged Signature    : // SIG // <207 lines Base64 PKCS#7 material (SSL.com Timestamping Issuing RSA CA R1)>
                      // SIG // End signature block
```

  * **防御缓解**：切勿将 `// SIG //` 注释存在等同于可信签名，必须通过系统 `WinVerifyTrust` 校验签名完整性与证书撤销状态；静态检测应对含 `_0x` 十六进制数组且同时包含 `curl`/`rundll32` 关键字的脚本拦截，行为层应阻断 `wscript.exe` 派生 `curl` 或 `rundll32` 加载非系统目录 DLL。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `TA577_(Pikabot)_74b1ea0f99dac356.js` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9/](https://bazaar.abuse.ch/sample/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9/)（来源池：`live_malwarebazaar`；原档案记录交付名 `Noteac.js`）
  * **SHA-256**：`74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/TA577_(Pikabot)_74b1ea0f99da_74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/TA577_(Pikabot)_74b1ea0f99dac356.js`
  * **关联本地历史归档路径**：[74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/74b1ea0f99dac356/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.js)；[74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/74b1ea0f99dac3561cef1b1a1db2a7173c3cd07875844eb9469e558b7db082f9.zip)
