# [事件] Chrome网页乱码弹窗提示缺少HoeflerText字体包诱导下载运行木马

* **攻击类型**：网页篡改浮层诱骗（EITest 活动）· 伪造浏览器缺少字体更新弹窗诱导下载执行下载器及远控木马（RAT）
* **活跃时间与地区**：2016 年 12 月首次出现 HoeflerText 弹窗手法，2017 年 1 月下旬起长期投递 Spora / Mole 等勒索软件（2017 年 7 月下旬一度停歇，7 月 16 日至 8 月 30 日期间 Unit 42 AutoFocus 监测到连续命中），2017 年 8 月下旬（重点分析样本采集于 2017 年 8 月 30 日，报告发布于 2017 年 9 月 1 日）转为投递 NetSupport Manager 远控木马 · 面向全球 Chrome 桌面浏览器（Windows 端）访客；早期受感染用户多遭遇勒索软件，2017 年 8 月末转向隐蔽远控。
* **涉事软件与样本**：
  * **仿冒目标**：Google Chrome 浏览器字体更新组件（伪称 `"Chrome Font Pack"`、`Google Inc. All Rights Reserved`）
  * **涉案落地木马与工具**：第一阶段恶意下载器 `Font_Chrome.exe`；第二阶段远控木马载荷为商业远控工具 **NetSupport Manager RAT（v11.00）**，早期同系列弹窗曾投递 **Spora**、**Mole** 勒索软件
  * **关联恶意域名与 URL / C2**：
    * 跳转/载荷分发：`hxxp://demo.ore.edu[.]pl/book1.php`（`46.248.168[.]49:80`）、`boss777[.]ga`（`51.15.9[.]99:80`，请求 `GET /HELLO.exe`、`GET /joined1.exe`、`POST /JS/testpost.php`）
    * 远控回连域名与 C2：`pudgenormpers[.]com`（解析至 `94.242.198[.]167`，端口 `1488`，`POST hxxp://94.242.198[.]167/fakeurl.htm`）、`invoktojenorm[.]com`（解析至 `94.242.198[.]168`，端口 `1488`，`POST hxxp://94.242.198[.]168/fakeurl.htm`）
  * **主机释放路径**：`C:\Users\[username]\AppData\Local\temp\[9 random characters].jpg.exe`、`C:\Users\[username]\AppData\Roaming\AppleDesk1`、`C:\Users\[username]\AppData\Roaming\AppleDesk2`
  * **样本 SHA-256 哈希**：
    * 下载器 `Font_Chrome.exe`（样本一，168,905 字节）：`23579722efb0718204860c19a4833d20cb989d50a7c5ddd6039982cf5ca90280`
    * 后续载荷 `HELLO.exe` / `[9 random characters].jpg.exe`（2,665,634 字节）：`8cbbb24a0c515923293e9ff53ea9967be7847c7f559c8b79b258d19da245e321`
    * 下载器 `Font_Chrome.exe`（样本二，169,796 字节）：`463bef675e8e100eb30aeb6de008b9d96e3af6c3d55b50cc8a4736d7a11143a0`
    * 后续载荷 `joined1.exe` / `[9 random characters].jpg.exe`（2,665,612 字节）：`8188732c8f9e15780bea49aced3ef26940a31c18cf618e2c51ae7f69ef53ea10`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑网站文本乱码渲染与浏览器分流

* **行为序列与强迫交互**：
  1. 受害者使用桌面浏览器访问被 EITest 活动入侵篡改的正常网站。
  2. 攻击者脚本根据访客浏览器指纹（User-Agent）将网络流量分流为两条不同诱骗路径：若检测到访客使用 Microsoft Internet Explorer，则弹出带有电话号码的虚假杀毒警报以实施技术支持诈骗；若检测到访客使用 Google Chrome，则将网页原有文字内容替换为满屏不可读的乱码字符（实测显示为大量菱形问号替换符）。
  3. 在乱码背景页面之上，网页立即叠加一层仿冒 Google Chrome 官方视觉风格的白色模态弹窗，借“页面字体缺失导致显示异常”制造视觉与认知障碍，迫使用户认为必须修补字体才能正常阅读网页。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Chrome 字体缺失模态弹窗文案】**
> * `"The \"HoeflerText\" font wasn't found."`（未找到 "HoeflerText" 字体。）
> * `"The web page you are trying to load is displayed incorrectly, as it uses the \"HoeflerText\" font. To fix the error and display the text, you have to update the \"Chrome Font Pack\"."`（您尝试加载的网页显示不正确，因为它使用了 "HoeflerText" 字体。要修复此错误并显示文本，您必须更新 "Chrome Font Pack"。）
> * `"Manufacturer: Google Inc. All Rights Reserved"`（制造商：Google Inc. 保留所有权利）
> * `"Current version: Chrome Font Pack 53.0.2785.89"`（当前版本：Chrome Font Pack 53.0.2785.89）
> * `"Latest version: Chrome Font Pack 57.2.5284.21"`（最新版本：Chrome Font Pack 57.2.5284.21）
> * `"Update"`（更新）

![阶段 1 实景（报告原图）：Chrome 访问被黑站点后页面变为乱码并弹出高仿 Chrome HoeflerText 字体包更新提示框](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--713459ab11_90f873dd.png)

#### 阶段 2：点击 Update 触发假字体安装程序下载与运行引导

* **行为序列与强迫交互**：
  1. 受害者点击虚假字体弹窗右下角蓝色的 `Update` 按钮后，页面通过被黑链或恶意中转地址触发浏览器下载恶意可执行文件 `Font_Chrome.exe`（文件大小为 168,905 字节或 169,796 字节的恶意下载器）。
  2. 与此同时，弹窗内的界面内容切换为分步引导画面：页面左侧叠加一个醒目的绿色向下大箭头，直接指向 Chrome 窗口左下角的下载栏位置。
  3. 界面配合 Windows 系统“打开文件 - 安全警告（Open File - Security Warning）”的示范截图与文字指示，手把手引导受害者点击左下角下载栏中的 `.exe` 文件并在随后弹出的系统安全确认框中点击 `Run`（运行）。
* **真实诱骗原话 / 界面文案**：

> **【下载完成后的界面运行引导文案】**
> * `"The \"HoeflerText\" font wasn't found."`（未找到 "HoeflerText" 字体。）
> * `"bottom left corner of the screen you'll see the download bar. Click on the ... item."`（在屏幕左下角您将看到下载栏。点击该程序条目。）
> * `"Yes (Run) in order to see the correct content on the web page."`（点击“是（运行）”以查看网页上的正确内容。）
> * 附带系统安全弹窗示范图内文字：`"Open File - Security Warning / Do you want to run this file?"`（打开文件 - 安全警告 / 您要运行此文件吗？）

![阶段 2 实景（报告原图）：点击 Update 下载 Font_Chrome.exe 后弹窗切换为绿色大箭头引导用户点击左下角下载项并确认运行](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--713459ab11_638302b8.png)

#### 阶段 3：执行下载器拉取二阶段恶意载荷

* **行为序列与强迫交互**：
  1. 受害者双击运行 `Font_Chrome.exe` 后，该恶意下载器并未安装任何字体，而是在后台向 `boss777[.]ga`（`51.15.9[.]99`）发起 HTTP 请求（如 `GET /HELLO.exe` 或 `GET /joined1.exe`），拉取约 2.66 MB 的二阶段可执行载荷。
  2. 二阶段载荷被写入本地临时目录 `C:\Users\[username]\AppData\Local\temp\[9 random characters].jpg.exe` 并立即启动执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为静默后台下载执行，无进一步面向用户的伪装对话）。

#### 阶段 4：植入 NetSupport Manager 远控木马并回连控制端

* **行为序列与强迫交互**：
  1. 二阶段载荷在受害者 Windows 主机上静默安装商业远程控制工具 **NetSupport Manager RAT（v11.00）**，并将配置与组件释放至 `C:\Users\[username]\AppData\Roaming\AppleDesk1` 或 `AppleDesk2` 目录。
  2. 感染完成后，木马向外部 C2 域名 `pudgenormpers[.]com`（`94.242.198[.]167`）或 `invoktojenorm[.]com`（`94.242.198[.]168`）的 `1488` 端口发送 `POST /fakeurl.htm` 请求建立持久远程控制通道。
  3. 由于其载荷从早期的勒索软件（Spora / Mole）切换为远控木马（RAT），受害者在日常使用电脑时几乎察觉不到异常，攻击者借此获得主机的长期灵活控制权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Unit 42: EITest Fake HoeflerText Font Popups](https://unit42.paloaltonetworks.com/unit42-hoeflertext-popups-targeting-google-chrome-users-now-pushing-rat-malware)
