# [sample] macOS LoseLose 伪装街机射击游戏诱导玩家交互触发本机文件删除破坏性样本（dd4e6795）

* **攻击类型**：macOS 游戏化交互诱导与破坏性删档木马（`LoseLose`） · 完整可玩 OpenFrameworks 街机射击游戏外衣 + 将用户主目录文件映射为敌机并在玩家击杀交互时调用 `rm -r` 永久删档
* **活跃时间与地区**：2009-09 发布/首次捕获（Zach Gage / `stfj.net` 制作，随后被 Intego 与 Objective-See 收录为经典破坏性 macOS 恶意软件/艺术对照样本） · 未披露实际受影响用户数量与具体损失统计
* **涉事软件与样本**：
  * **恶意家族 / 伪装应用**：`LoseLose`（应用包 `lose lose.app`，Bundle ID：`com.yourcompany.openFrameworks`，`CFBundleExecutable`：`lose lose`）
  * **开发者标识与签名**：程序内自述作者 `by zach gage // stfj.net // 2009`；主 Mach-O 可执行体 **完全未签名**（`signed=false`、`adhoc=false`，无证书与 `Entitlements`）
  * **归档结构与体积**：内层分发包 `LoseLose.zip`（`6,044,154` 字节，实测含 `45` 个 ZIP 成员，含 `lose lose.app`、`data/` 下 `ship1–3.png`/`stars1–2.png`/`explosion.wav`/`hurt.wav`/`laser3.wav`/背景音乐 MP3 与像素字体 `PixelSplitter-Bold.ttf`/`victor-pixel.ttf` 及 `read me.txt`）；主 Mach-O `lose lose` 体积 `3,691,880` 字节（32 位 i386 Mach-O，魔数 `0xcefaedfe`）
  * **高分榜外联接口与硬编码凭据（已去活）**：`hxxp://www[.]stfj[.]net/loselose/highscore[.]php?action=submit&admin_user=stfjnet_loselo2&admin_pass=AF8UQTjgAhgja9242&name=...&score=...&access_code=52098743029785254537`
  * **SHA-256 哈希**：
    * 内层分发包 `LoseLose.zip`：`dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840`
    * 主可执行体 `lose lose`：`0e600ad7a40d1d935d85a47f1230a74e3ad4fd673177677827df9bca5bcb83e2`
    * Objective-See 外层归档 `LoseLose.zip`（`6,044,892` 字节）：`0fa4d511f0870f596517a402d3a833ae5488f3f136c932361008a76d3cedd73d`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LoseLose_dd4e67950158_LoseLose.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LoseLose_dd4e67950158511e.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以独立街机小游戏形式分发并诱导启动

* **行为序列与强迫交互**：
  1. 样本以 `LoseLose.zip` 压缩包形式传播，解包后包含完整的 macOS `.app` 应用目录与自述文件 `read me.txt`，视觉和交互形态与常规复古像素太空射击游戏一致。
  2. 全程不申请 TCC 隐私权限、不触发系统授权弹窗也不诱导输入系统密码；用户双击运行 `lose lose.app` 后直接以当前登录用户身份启动 OpenGL / GLUT 游戏窗口。
* **真实诱骗原话 / 界面文案**：

> **【随包 `read me.txt` 原文规则说明】**
> * `"Although lose/lose is a video-game, everything that happens while you play is real."`（尽管 lose/lose 是一款电子游戏，你在游玩过程中发生的一切都是真实的。）
> * `"Each alien is procedurally generated out of a file on your computer. When you kill an alien, the file it was created from is destroyed."`（每一个外星敌机都由你电脑上的一个文件程序化生成。当你击杀一个外星敌机时，生成它的那个文件就会被销毁。）
> * `"On the other hand, if you are killed, the application itself will be destroyed."`（另一方面，如果你被击杀，该应用程序自身将被销毁。）

#### 阶段 2：游戏启动警告屏与键盘操作引导

* **行为序列与强迫交互**：
  1. 游戏初始化进入主画面后，首先展示警示语与玩法说明，明确提示游玩 `lose/lose` 可能导致硬盘文件被删除，同时以 `"press any key to continue//"` 与 `"press any key to begin"` 引导玩家按键进入正式游戏循环。
  2. 玩家通过方向键移动飞船、空格键发射子弹，进入游戏状态机后即进入真实文件系统枚举与破坏闭环。
* **真实诱骗原话 / 界面文案**：

> **【主程序 `lose lose` 二进制内置界面原话（实测字节提取）】**
> * `"!! Warning !! "`（！！警告！！）
> * `"playing lose/lose will likely result in files on your hard drive being deleted//"`（游玩 lose/lose 很可能导致你硬盘上的文件被删除//）
> * `"I take no responsibility for loss of any data// you have been warned// press any key to continue//"`（本人对任何数据丢失概不负责// 你已被警告// 按任意键继续//）
> * `"killing in lose/lose deletes your files"`（在 lose/lose 中击杀敌机将删除你的文件）
> * `"lose/lose — control with arrow keys — shoot with space — press any key to begin — a game of consequences//"`（lose/lose — 方向键控制 — 空格键射击 — 按任意键开始 — 一场关于后果的游戏//）

#### 阶段 3：击杀敌机触发本机文件递归删除与战败自毁

* **行为序列与强迫交互**：
  1. 游戏核心类 `testApp` 调用 `getHomeDir()` 定位用户主目录，并通过 `getNextFile()` 与 `isDirectory()` 递归遍历目录树，借助 `newEnemy()` 将用户个人文件一对一绑定为屏幕上的外星敌机。
  2. 每当玩家按下空格键击落一架敌机，程序即以当前用户上下文权限调用 `testApp::deleteFile()`（内部构造 `"rm -r \""` 命令）直接删除对应本地文件或目录，而非移入废纸篓。
  3. 若玩家操控的飞船触碰敌机失败（`"you lost"`），`testApp::deleteSelf()` 会自删应用本体；若通关或结算结束，则提示输入 `"Player Name: "` 并向 `hxxp://www[.]stfj[.]net/loselose/highscore[.]php` 提交得分与硬编码校验口令。
* **真实诱骗原话 / 界面文案**：

> **【游戏结算与提示文本（实测字节提取）】**
> * `" score / "` · `"you lost"` · `"you won!"` · `"Home Directory: "` · `"Player Name: "`（得分 / 你输了 / 你赢了！ / 主目录： / 玩家名称：）

---

### 真实样本静态逆向与代码对抗特征

* **C++ OpenFrameworks 游戏工程结构与关键符号**：
  * 主二进制 `lose lose`（`3,691,880` 字节）编译路径残留在调试符号中：`/Users/zachgage/Projects/openFrameworks/of_preRelease_v0.06_xcode_FAT/apps/zach/virus/src/testApp.cpp`；动态链接 `OpenGL`、`GLUT`、`QuickTime`、`AudioToolbox`、`Carbon`、`CoreServices`、`CoreFoundation` 及随包音画库 `libfmodex.dylib`。
  * 实测导出的核心类方法符号清晰还原文件映射与删除链路：
    ```text
    __ZN7testApp10getHomeDirEv
    __ZN7testApp11getNextFileEv
    __ZN7testApp11isDirectoryESs
    __ZN7testApp13nextDirectoryESs
    __ZN7testApp13prevDirectoryEv
    __ZN7testApp8newEnemyEv
    __ZN7testApp10deleteFileESs
    __ZN7testApp10deleteSelfEv
    ```
* **明文删除指令碎片与高分榜接口凭据（已去活）**：
  * 二进制明文字符串含 shell 递归删除片段 `rm -r "`，不依赖特权提权或内核漏洞即可借用户自身权限大面积删毁主目录文件。
  * 高分榜提交 URL 将管理凭据与访问码直接硬编码于明文字符串表：`hxxp://www[.]stfj[.]net/loselose/highscore[.]php?action=submit&admin_user=stfjnet_loselo2&admin_pass=AF8UQTjgAhgja9242&name=...&score=...&access_code=52098743029785254537`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立抓取网页正文（以下外部分析链接源自本地 Objective-See 归档内附 `readme.txt` 原文记录）：
    * [Intego Mac Security Blog: LoseLose - Is It a Game? Is It Malware? It's Both!](https://www.intego.com/mac-security-blog/loselose-is-it-a-game-is-it-malware-its-both/)
* **真实下载样本**：
  * **来源池**：Objective-See 公开样本归档（密码 `infect3d`） · 内层分发包 SHA-256：`dd4e67950158511eb7c3ac1a047b551a08da73416d45c2ce3b0e507b40274840`（主可执行体 `lose lose` SHA-256：`0e600ad7a40d1d935d85a47f1230a74e3ad4fd673177677827df9bca5bcb83e2`；外层归档 `LoseLose.zip` SHA-256：`0fa4d511f0870f596517a402d3a833ae5488f3f136c932361008a76d3cedd73d`）
  * **本地样本总库原始归档**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/LoseLose_dd4e67950158_LoseLose.zip`
  * **本地样本总库解包实样**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/LoseLose_dd4e67950158511e.zip`
  * **本地历史归档路径**：[LoseLose_LoseLose.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dd4e67950158511e/LoseLose_LoseLose.zip)（原始归档：`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\LoseLose.zip`）
