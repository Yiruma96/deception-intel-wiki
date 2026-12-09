# [APT] OSX WindTail伪装政府会议公文图标诱导点击打开确认框持久化窃密案

* **攻击类型**：高危权限诱导与系统特性滥用（鱼叉式钓鱼邮件/恶意网页触发 Safari 自动解压 + macOS 自定义 URL Scheme 自动注册 + 办公文档图标/文件名伪装诱导点击打开确认框）
* **活跃时间与地区**：2018 年（披露邮件样本日期为 2018-01-04 17:03:57 GMT+4；DarkMatter 于 2018-08-30 Hack in the Box GSEC Singapore 首次公开；Objective-See 于 2018-08-30 与 2018-12-20 发布深度逆向报告） · 中东地区（针对特定国家政府部门及关键基础设施内的指定个人实施高定向间谍监控） · 4 个被捕获的 `OSX.WindTail` 变体样本中，3 个在 VirusTotal 上检出率为 `0`、另 1 个仅被 `2` 款引擎检出（尽管苹果已吊销其签名证书）
* **涉事软件与样本**：
  * **威胁组织与恶意家族**：WindShift APT 组织；`OSX.WindTail`（`OSX.WindTail.A`、`OSX.WindTail.B`）及同系列 `OSX.WindTape`
  * **伪装应用包与 SHA-1 哈希**：
    * `Meeting_Agenda.zip`（SHA-1：`4613f5b1e172cb08d6a2e7f2186e2fdd875b24e5`，幻灯片中亦标为 `WINDTAIL.B macOS malware`）
    * `NPC_Agenda_230617.zip`（SHA-1：`df2a83dc0ae09c970e7318b93d95041395976da7`）
    * `Scandal_Report_2017.zip`（SHA-1：`6d1614617732f106d5ab01125cb8e57119f29d91`）
    * `Final_Presentation.zip` / `Final_Presentation.app`（SHA-1：`da342c4ca1b2ab31483c6f2d43cdcc195dfe481b`）
  * **包标识与代码签名信息（以 `Final_Presentation.app` 为例）**：
    * Bundle Identifier：`com.alis.tre`
    * 主可执行文件：`usrnode`（`Contents/MacOS/usrnode`）
    * 苹果开发者团队 ID：`TeamIdentifier=95RKE2AA8F`（签名证书已被吊销：`CSSMERR_TP_CERT_REVOKED`，`Info.plist=not bound`）
    * 自定义 URL Scheme：`openurl2622007`（DarkMatter 披露的 `OSX.WindTail.A` 样本使用 `openurl2622015`）
  * **C2 服务器域名与脚本路径**：
    * `flux2key.com`（`http://flux2key.com/liaROelcOeVvfjN/fsfSQNrIyxeRvXH.php?very=%@&xnvk=%@`）
    * `string2me.com`（`string2me.com/qgHUDRZiYhOqQiN/kESklNvxsNZQcPl.php`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉式邮件与短信追踪定向触达目标

* **行为序列与强迫交互**：
  1. WindShift APT 拥有专用且先进的鱼叉式钓鱼基础设施，在侦察阶段通过发送带有追踪像素的钓鱼邮件与短信（SMS）持续追踪中东特定政府及关键基础设施目标人员（并在凭据收割阶段仿冒国际与本地平台服务商）。
  2. 例如 DarkMatter 在演讲中展示的一封捕获自 2018 年 1 月 4 日（17:03:57 GMT+4）的实战钓鱼邮件：发件人使用 Gmail 邮箱向目标发送主题为 `"FYI"` 的简短邮件，内含邮件追踪组件与名为 `Meeting_Agenda.zip` 的附件；另通过钓鱼链接将目标引流至攻击者控制的恶意网页。
* **真实诱骗原话 / 界面文案**：

> **【鱼叉式钓鱼邮件原话（来自 DarkMatter 实证幻灯片截图）】**
> * 邮件主题：`"FYI"`（仅供参考）
> * 邮件正文：`"Please find the attachment"`（请查收附件）
> * 诱饵附件：`Meeting_Agenda.zip`（会议议程）
>
> **【原文转述话术】**
> * DarkMatter 报告摘要指出，该组织在侦察阶段通过鱼叉钓鱼邮件与短信（SMS）持续追踪指定个人，并在后续凭据窃取阶段仿冒全球及本地平台服务商欺骗受害者。

![阶段 1 实景（报告原图）：DarkMatter 披露的 WindShift 实战鱼叉钓鱼邮件截图（主题 FYI、正文 Please find the attachment、内嵌邮件追踪像素及 WINDTAIL.B 载荷附件 Meeting_Agenda.zip）](../../assets/report_screenshots/p1_perm/objective-see-org-8db557aedc_a6abe23e.png)

#### 阶段 2：利用 Safari 自动解压机制静默落盘并注册自定义 URL Scheme

* **行为序列与强迫交互**：
  1. 目标在 macOS 端访问受控恶意网页后，页面自动触发下载一个包含恶意 `.app` 应用程序包的 `.zip` 压缩文件（如 `Final_Presentation.zip`、`Meeting_Agenda.zip` 等）。
  2. 由于 Safari 默认开启 `"Open 'safe' files after downloading"`（下载后自动打开“安全”文件），浏览器在下载完成后自动将 `.zip` 解压，使 `.app` 应用包直接落盘至用户文件系统。
  3. 应用程序包一经写入磁盘，macOS 即自动向 Launch Services 守护进程（`lsd`）发送 XPC 消息；`lsd` 自动解析应用内的 `Info.plist`，提取 `CFBundleURLTypes` / `CFBundleURLSchemes` 声明的自定义协议（如 `openurl2622007` 或 `openurl2622015`），将其持久化注册进系统 Launch Services 数据库，全程无需用户安装或拖拽操作。
* **真实诱骗原话 / 界面文案**：

> **【诱饵文件名与视觉伪装特征】**
> * 压缩包及应用名伪装为常见政府或办公文档：`Meeting_Agenda.zip`、`NPC_Agenda_230617.zip`、`Scandal_Report_2017.zip`、`Final_Presentation.zip`。
> * 应用图标刻意仿冒 Microsoft Office / Excel 电子表格图标（DarkMatter 指出：`"[the WindShift] attackers gave a backdoor a realistic look by mimicking an Excel sheet icon"`）。

![阶段 2 实景（报告原图）：Objective-See 绘制的 WindShift 利用 Safari 自动解压与 macOS 自定义 URL Scheme 自动注册实施远程感染五步流程图](../../assets/report_screenshots/p1_perm/objective-see-org-8db557aedc_a4896e58.png)

#### 阶段 3：网页调用自定义协议唤起应用并诱骗点击系统打开确认框

* **行为序列与强迫交互**：
  1. 恶意网页通过 JavaScript 立即跳转到已注册的自定义 URL Scheme（如原理验证中的 `window.location.replace('windshift://');`，实际样本对应 `openurl2622007://` 等），触发 macOS Launch Services 查找并启动对应恶意 `.app`。
  2. 在较新版 Safari 中，浏览器会弹出询问是否允许打开目标应用的提示框，框内引号中展示的名称完全由攻击者通过 `.app` 包名控制（在 El Capitan 默认版等早期 Safari 中甚至无此提示而直接尝试启动）。
  3. 恶意应用携带有效的苹果开发者签名（TeamID `95RKE2AA8F`，案发时未被吊销），因此默认配置下的 Gatekeeper 直接放行而不予拦截。
  4. 随后 macOS 文件隔离机制（File Quarantine）弹出首次运行互联网下载应用的确认框；面对拟真的 Excel 表格图标与贴近日常政务/会议场景的公文文件名，受害者误以为正在打开普通办公文档，点击 `"Allow"`（允许）从而启动了隐藏运行的恶意二进制 `usrnode`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Safari 自定义协议唤起确认框与 macOS 文件隔离（File Quarantine）首次运行确认弹窗中，均展示由攻击者控制的会议/报告应用名称（如 `Final_Presentation`、`Meeting_Agenda`）及逼真 Microsoft Office 表格图标，诱导用户点击 `"Allow"`（允许）而非 `"Cancel"`（取消）放行执行。（Objective-See 另指出攻击者还可利用 Unicode 同形异义字符在应用名中伪造如 `Attachment.TXT` 等文档扩展名外观以降低警觉。）

#### 阶段 4：隐藏 Dock 图标、自拷贝持久化、AES 解密与文档窃密回传

* **行为序列与强迫交互**：
  1. **隐身与登录项持久化**：`Info.plist` 中设置 `NSUIElement=1`，使 `usrnode` 启动后不显示 Dock 图标与顶部菜单栏；主函数 `main()` 随即调用 `LSSharedFileListCreate`（`_kLSSharedFileListSessionLoginItems`）与 `LSSharedFileListInsertItemURL` 将自身加入系统登录项（Login Items），实现开机自启。
  2. **植入标识生成与目录迁移**：`applicationDidFinishLaunching:` 生成格式化时间戳与随机数并写入包内 `Contents/Resources/date.txt`（若写入失败则写入 `NSUserDefaults` 键 `GenrateDeviceName`），作为植入体唯一标识；随后调用 `tuffel` 方法将应用本体移动至用户库目录 `/Users/<user>/Library/`，并通过 `/usr/bin/open -a "/Users/user/Library/Final_Presentation.app"` 启动持久化副本。
  3. **解密目标扩展名与 C2 通信窃密**：程序调用 `yoop:` 方法配合硬编码 AES 密钥解密内嵌配置字符串，获取重点搜集的文件扩展名（包括 `doc`、`pdf`、`db` 等办公文档与数据库文件），并由后台线程 `mydel` / `myDel` 连接解密后的 C2 接口（`flux2key.com` 与 `string2me.com`），执行文件外传与远程任意命令执行等标准后门功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **代码签名核验与 `Info.plist` 关键配置（`Final_Presentation.app`）**：
  ```bash
  $ codesign -dvvv Final_Presentation.app
  Executable=Final_Presentation.app/Contents/MacOS/usrnode
  Identifier=com.alis.tre
  Format=app bundle with Mach-O thin (x86_64)
  ...
  Authority=(unavailable)
  Info.plist=not bound
  TeamIdentifier=95RKE2AA8F
  Sealed Resources version=2 rules=12 files=4
  Internal requirements count=1 size=204

  $ spctl --assess Final_Presentation.app
  Final_Presentation.app: CSSMERR_TP_CERT_REVOKED
  ```
  `Contents/Info.plist` 中声明了隐藏界面运行与自定义 URL Scheme 处理器：
  ```xml
  <key>CFBundleExecutable</key>
  <string>usrnode</string>
  <key>CFBundleIdentifier</key>
  <string>com.alis.tre</string>
  <key>CFBundleURLTypes</key>
  <array>
    <dict>
      <key>CFBundleURLName</key>
      <string>Local File</string>
      <key>CFBundleURLSchemes</key>
      <array>
        <string>openurl2622007</string>
      </array>
    </dict>
  </array>
  <key>LSMinimumSystemVersion</key>
  <string>10.7</string>
  <key>NSUIElement</key>
  <string>1</string>
  ```
* **登录项持久化反汇编（`main()` 函数）**：
  ```c
  int main(int arg0, int arg1, int arg2, int arg3, int arg4, int arg5) {
      r12 = [NSURL fileURLWithPath:[[NSBundle mainBundle] bundlePath]];
      rbx = LSSharedFileListCreate(0x0, _kLSSharedFileListSessionLoginItems, 0x0);
      LSSharedFileListInsertItemURL(rbx, _kLSSharedFileListItemLast, 0x0, 0x0, r12, 0x0, 0x0);
      ...
      rax = NSApplicationMain(r15, r14);
      return rax;
  }
  ```
* **植入体标识生成与持久化副本启动（`applicationDidFinishLaunching:` 与 `tuffel`）**：
  * `applicationDidFinishLaunching:` 读取或创建 `Contents/Resources/date.txt`（格式 `dd-MM-YYYYHH:mm:ss` + `arc4random()` 后两位，如 `2012201800380925`），失败时设置 `NSUserDefaults` 键 `GenrateDeviceName` 为 `1`，随后调用 `[self read]`、`[self tuffel]` 并分离线程执行 `mydel`。
  * `tuffel` 将应用迁移至 `~/Library/` 并通过 `/usr/bin/open` 拉起持久化副本：
    ```text
    path: /usr/bin/open
    args: (open, "-a", "/Users/user/Library/Final_Presentation.app")
    ```
* **字符串 AES 解密与硬编码密钥（`yoop:` 与 `myDel`）**：
  ```objc
  -(void *)yoop:(void *)arg2 {
      rax = [[[NSString alloc] initWithData:[[yu decode:arg2] AESDecryptWithPassphrase:cfstring__] encoding:0x1] stringByTrimmingCharactersInSet:[NSCharacterSet whitespaceCharacterSet]];
      return rax;
  }
  ```
  * 硬编码解密密钥（与 `OSX.WindTail.A` 一致）：`cfstring___100013480` → `u"æ$&łŁńŚŽ~Ę?|!~<Œ"`。
  * 动态断点转储的明文 C2 URL 与目标文件扩展名：
    * `http://flux2key.com/liaROelcOeVvfjN/fsfSQNrIyxeRvXH.php?very=%@&xnvk=%@`
    * `string2me.com/qgHUDRZiYhOqQiN/kESklNvxsNZQcPl.php`
    * 目标文档扩展名包括 `doc`、`pdf`、`db` 等。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Analyzing WindShift's Implant: WindTail - Objective-See](https://objective-see.org/blog/blog_0x3B.html)
  * [Remote Mac Exploitation Via Custom URL Schemes - Objective-See](https://objective-see.org/blog/blog_0x38.html)
