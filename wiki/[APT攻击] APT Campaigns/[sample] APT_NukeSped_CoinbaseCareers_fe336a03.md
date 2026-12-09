# [sample] 朝鲜 Lazarus NukeSped 假 Coinbase 招聘 .pdf_ 后门（Universal Fat Mach-O 伪装 Safari 字体同步代理实样）

* **攻击类型**：APT 定向社工鱼叉攻击 · 假冒高薪招聘文档扩展名尾随下划线伪装、盗用开发者证书签名 Universal Fat Mach-O 自释放掩护 PDF 并部署 LaunchAgents 持久化后门
* **活跃时间与地区**：诱饵文件名标记 `2022_07`（收录于 Objective-See macOS 恶意样本归档 `NukeSped.zip`） · 归属关联朝鲜 Lazarus 组织 Operation Dream Job 针对加密货币行业高薪求职者的定向间谍行动 · 原文未披露具体发案数与感染规模
* **涉事软件与样本**：伪装诱饵二进制 `Coinbase_online_careers_2022_07.pdf_`（归档内路径 `NukeSped/N/Coinbase_online_careers_2022_07.pdf_`，`958,160` 字节，Universal Fat 双架构 `x86_64` + `arm64` Mach-O） · 同归档伴随文件 `Esilet.dmg`、`FinderFontsUpdater`（`186,240` 字节，同证书签名）与诱饵 `readme.txt`（整包 `NukeSped.zip` 体积 `81,185,882` 字节，含 `7` 项，归档 SHA-256 `c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f`） · 恶意家族 `NukeSped` · 代码签名证书与标识 `Developer ID Application: Shankey Nohria (264HFWQH63)`、`signing_id = SelfExtractor`、`TeamID = 264HFWQH63` · 持久化与释放路径 `/Library/LaunchAgents/com.safari.fontsyncagent.plist`（内嵌 plist 模板含 `<key>Label</key><string>iTunes_trush</string>`）、`/Library/Fonts/safarifontsagent`、`/Library/Fonts/Coinbase_online_careers_2022_07.pdf`、`/FinderFontsUpdater.app`、`/Users/home/Library/Fonts/Log.txt` · 链接系统网络库 `libcurl.4.dylib` · 核心载荷 SHA-256：`fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/NukeSped_fe336a032b56_NukeSped.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/NukeSped_fe336a032b564eef.pdf_`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒 Coinbase 高薪招聘文档投递与尾随下划线扩展名欺骗

* **行为序列与强迫交互**：
  1. 朝鲜 Lazarus 组织延续 Operation Dream Job 经典猎头诱骗路线，面向加密货币行业工程与产品求职者投递以假 Coinbase 招聘职位简章为名义的压缩包/磁盘镜像附件。
  2. 核心恶意载荷命名为 `Coinbase_online_careers_2022_07.pdf_`（在 `.pdf` 后追加尾随下划线 `_`），同时搭配文档图标视觉外观与嵌入式 Adobe PDF 元数据，诱使目标将其误认为合法招聘简章 PDF 文件并双击打开。
* **真实诱骗原话 / 界面文案**：

> **【伪装诱饵文件名】**
> * `"Coinbase_online_careers_2022_07.pdf_"`（“Coinbase 2022 年 7 月在线招聘职位简章.pdf_”）

#### 阶段 2：盗用有效 Developer ID 签名降低 Gatekeeper 告警并静默运行

* **行为序列与强迫交互**：
  1. 当用户打开 `Coinbase_online_careers_2022_07.pdf_`（必要时受社工诱导绕过安全提示手动允许运行）后，由于该 `958,160` 字节的 Universal Fat Mach-O 携带有效或盗用的开发者签名 `Developer ID Application: Shankey Nohria (264HFWQH63)`（非 adhoc 签名，`signing_id = SelfExtractor`），可显著降低 macOS Gatekeeper 拦截告警级别。
  2. 该纯 C/C++ 编译的二进制文件全程不绘制任何密码框、权限申请窗或应用安装向导（`objc_classes` 与 `objc_methods` 均为空），在用户毫无察觉的状态下直接进入后台自释放流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：自释放掩护 PDF 并抹除 Terminal 运行痕迹

* **行为序列与强迫交互**：
  1. 载荷通过 C++ 封装函数 `__Z6popen2PKcPiS1_`、`__Z5ShellPcS_` 与 `/bin/bash -c` 执行系统命令，从内嵌数据段（`_data`、` _data2`、` _data3`、` _data4`、` _data5`）释放掩护招聘 PDF 至 `/Library/Fonts/Coinbase_online_careers_2022_07.pdf`，并调用 `open '...'` 弹出真实可读的招聘简章迷惑受害者。
  2. 为消除双击可执行二进制时 macOS 弹出的终端窗口痕迹，脚本紧接执行 `killall Terminal` 并清理 `rm -rf '/Users/.../Library/Saved Application State/com.apple.Terminal.savedState'`，同时通过 `tar zxvf '...' -C '...'` 解包并运行 `open -a '.../FinderFontsUpdater.app'`，在视觉上完成“文档即安装”的伪装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：伪装 Safari 字体同步代理驻留 LaunchAgents 持久化

* **行为序列与强迫交互**：
  1. 载荷通过 `__Z15IsSafariFAExistv` 调用 `pgrep -f safarifontsagent` 检查后台进程互斥，避免重复驻留。
  2. 若未运行，则将自身组件投放至 `/Library/Fonts/safarifontsagent`（及相关 `/safarifontsagent_`、`/fontsupdater_` 路径），并向 `/Library/LaunchAgents/` 写入持久化配置 `com.safari.fontsyncagent.plist`（程序内嵌 plist 模板还包含 `Label = iTunes_trush`、`RunAtLoad = true`、`KeepAlive = true`），将其伪装为 Safari 字体同步服务。
  3. 持久化生效后，恶意代理随系统登录自启动，并借助链接的 `libcurl.4.dylib` 网络库与外部 C2 建立远控通信（注：具体 C2 域名/IP 未在该单包明文字符串中暴露）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 物理指纹与代码签名取证（实样 `fe336a03...pdf_`，`958,160` 字节）**：
  * 文件头魔数为 `cafebabe 00000002`，为原生支持 `x86_64` 与 `arm64` 的 Universal Fat Mach-O 可执行文件（非单架构、非纯 PDF）。
  * 代码签名非 adhoc，签名链为 `Developer ID Application: Shankey Nohria (264HFWQH63)`，`TeamID = 264HFWQH63`，`signing_id = SelfExtractor`。
  * 头部/资源区携带 Adobe XMP/RDF 元数据命名空间（`xmlns:x="adobe:ns:meta/"`、`http://ns.adobe.com/pdf/1.3/`、`http://ns.adobe.com/xap/1.0/`、`http://purl.org/dc/elements/1.1/`）。
* **C++ 符号、Shell 落盘路径与 LaunchAgent Plist 模板实证**：

```text
C++ Symbols (objc_classes=[], objc_methods=[]):
  _main
  __Z11startDaemonv
  __Z15IsSafariFAExistv
  __Z6popen2PKcPiS1_
  __Z7pclose2i
  __Z5ShellPcS_
  __Z8WriteLogPc
  __Z10strreversePcS_
  __Z4itoaiPci
  __Z6thExecPv
  __Z11GetUserNamev

Embedded Shell & Path Strings (/bin/bash -c ...):
  /Library/LaunchAgents/com.safari.fontsyncagent.plist
  /Library/Fonts/safarifontsagent
  pgrep -f safarifontsagent
  tar zxvf '...' -C '...'
  open -a '.../FinderFontsUpdater.app'
  /Library/Fonts/Coinbase_online_careers_2022_07.pdf
  open '...' && rm -rf '/Users/.../Library/Saved Application State/com.apple.Terminal.savedState'
  killall Terminal
  /Users/home/Library/Fonts/Log.txt
```

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Label</key>
	<string>iTunes_trush</string>
	<key>OnDemand</key>
	<true/>
	<key>ProgramArguments</key>
	<array>
		<string></string>
	</array>
	<key>RunAtLoad</key>
	<true/>
	<key>KeepAlive</key>
	<true/>
</dict>
</plist>
```

* **静态对抗特征**：
  * **扩展名视觉伪装与多结构嵌合**：通过 `.pdf_` 尾划线混淆文件类型并内嵌 Adobe PDF RDF/XMP 元数据，在运行时释放真实 `.pdf` 至系统 `/Library/Fonts/` 目录打开掩护文档，同时静默杀死 Terminal 并删除 `com.apple.Terminal.savedState` 状态缓存以掩盖终端执行异常。
  * **盗用正式开发者签名与系统目录隐藏**：利用第三方开发者证书 `264HFWQH63` 绕过无签名拦截，并将后门本体与持久化项伪装为系统字体目录下的 `safarifontsagent` 与 `com.safari.fontsyncagent.plist`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本档案基于 Objective-See 收录实样与本地静态逆向整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Lazarus Operation Dream Job LinkedIn假猎头带毒编程测试攻击.md`）
* **真实下载样本**：
  * MalwareBazaar：`https://bazaar.abuse.ch/sample/fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853/`
  * 核心载荷 SHA-256：`fe336a032b564eef07afb2f8a478b0e0a37d9a1a6c4c1e7cd01e404cc5dd2853`（外层归档 `NukeSped.zip` SHA-256：`c00c36b90ab81e1f992991aa89125ea38500a013bc11b420e810a173ab9fcb2f`）
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/NukeSped_fe336a032b56_NukeSped.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/NukeSped_fe336a032b564eef.pdf_`
  * 语料库离线归档路径：[fe336a03_Coinbase_online_careers_2022_07.pdf_](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/fe336a032b564eef/inner_extracted/fe336a03_Coinbase_online_careers_2022_07.pdf_)
