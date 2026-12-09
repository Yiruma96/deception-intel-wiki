# [事件] Ducktail与Rhadamanthys假冒社媒广告版权侵权封停诱导解压双击伪装文档劫持商业账户案

* **攻击类型**：高危权限诱导 · 版权侵权限期封停恐吓鱼叉邮件 + DLL 侧载（DLL Side-loading）与浏览器会话/加密助记词窃密木马劫持 Meta Business 商业账户案
* **活跃时间与地区**：Ducktail 始于 2022 年 7 月（WithSecure 2022 年 7 月 26 日披露）；CopyRh(ight)adamantys 大规模行动始于 2024 年 7 月并持续活跃（Check Point Research 2024 年 11 月 6 日披露） · 覆盖全球多地区，Check Point 遥测显示波及美国、欧洲、中东、东亚及南美洲 · 观测到数百封冒充数十家知名企业的鱼叉邮件（其中近 70% 被冒充企业集中于娱乐/媒体及科技/软件行业），Check Point 附录披露数十个 Stage 2/3 组件、70 余个初始压缩包与近 30 个加载 DLL 的 SHA-256 哈希
* **涉事软件与样本**：
  * **恶意家族**：Rhadamanthys 窃密木马（v0.7 版本，含新引入的所谓“AI OCR”助记词识别模块 `ImgDat`）与 Ducktail 窃密木马（专注窃取浏览器 Cookie 与已认证的 Facebook 商务会话）
  * **伪装载体与合法签名宿主程序**：合法可执行文件（常被重命名）搭配同名侧载恶意 DLL：`Launcher.exe` + `msimg32.dll`、`AcroLicApp.exe` + `msimg32.dll`、`AdobeARM.exe` + `SensApi.dll`；压缩包内同步附带伪装 Adobe ESPS 或 PDF 诱饵文件；落地持久化组件伪装为 `Documents` 目录下的 `FirefoxData.dll`
  * **云盘与 C2 基础设施**：利用各个不同 Gmail 账号绑定对应的 `appspot.com` 链接跳转至 Dropbox 或 Discord 下载加密压缩包；Rhadamanthys C2 IP：`198.135.48.191`、`139.99.17.158`、`103.68.109.208`、`95.169.204.214`、`15.235.138.155`、`15.235.176.166`
  * **代表样本哈希（SHA-256）**：
    * 初始恶意压缩包（部分）：`d285677cba6acf848aa4869df74af959f60ef1bc1271b4032000fcdd44f407f2`、`2be6ad454fa9e87f78dea80d2855f1c14df81a881093a1a0d57f348377f477a8`、`9ef9c88cef51ee0fb77ea9a78dbe60651603ef807ddb6c44d5bda95cc9026527`、`e8aa9a061c6ea803faaf4c8d7a80c6886b4ee73d9a89a9dc6e87e3fecf7a6851`、`b1ac4ad92045e935c132214015188d27ec4382f930d0152dfb303695b708b38d`
    * 恶意 DLL（部分）：`cf9d93951e558ed22815b34446cfa2bd2cf3d1582d8bd97912612f4d4128a64e`、`48aaa2dec95537cdf9fc471dbcbb4ff726be4a0647dbdf6300fa61858c2b0099`、`00fc4b8a4c65c06766608f3ef3f92385c8e147f5991dabe290e33dd14b39ad44`
    * Stage 3 核心与 OCR 模块：`coredll.bin`（x86 `3737501bbd4abd0844da016c0263399e3c670ae52952b30ca46c6c96cf4e318d` / x64 `6012386eab453f4fb1cfb88fb5b05ba9ec71a838029ea51bcff4c0b5a2fbfad2`）、`imgdat.bin`（x86 `2625d99af56c79de32f9fba2332f63eb9c88707e9ea83985bce5df9022ced99a` / x64 `ffb264a19af7c8a8dd5357b62c45fcd3063ca946aa2710740c4e8b21f8e697d9`）、`bip39.txt`（`24ce42c2fd4a95c1b86bbee9bce1e1cf255bd0022e19bab6bd591afd68b7efdb`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充知名企业法务发送 Facebook 主页版权侵权 24 小时限期清理鱼叉邮件

* **行为序列与强迫交互**：
  1. 在 CopyRh(ight)adamantys 行动中，攻击者疑利用自动化或 AI 工具批量生成独立 Gmail 账号，按「一目标一发件账号」的模式向企业社交媒体管理员或营销团队投递定制化鱼叉邮件；邮件根据受害企业所在国家/地区自适应切换本地语言或英语（偶尔因自动化脚本出错而将韩语正文发往以色列目标，仅收件公司名实现本地化）。
  2. 邮件以知名企业（近 70% 为娱乐/媒体与科技/软件公司，例如冒充 Check Point Software Technologies）的法务代表口吻发出，声称受害者在运营的 Facebook 公共主页中非法使用了其图片和视频用于广告推广，要求在收到信函后 **24 小时内** 立即删除侵权素材并核对附件中的详细侵权清单；在 Ducktail 行动中，威胁行为者同样专门锁定位居企业 Facebook Business 广告账户访问权限链上的员工与个人开展社工引流。
* **真实诱骗原话 / 界面文案**：

> **【冒充 Check Point 法务代表鱼叉邮件全文（来自报告实景截图）】**
> * `"Dear"`
> * `"We, as legal representatives of Check Point Software Technologies, are writing this letter to express serious concerns regarding the infringement of our copyrights on your Facebook page."`（我们作为 Check Point Software Technologies 的法律代表，特此致函对贵方 Facebook 主页侵犯我司版权的行为表示严重关切。）
> * `"Based on our investigation, we have confirmed that you are illegally using our images and videos to advertise products on the Facebook page named [目标主页名] Israel."`（经调查，我们已确认贵方在名为……Israel 的 Facebook 主页上非法使用我司图片与视频进行产品广告宣传。）
> * `"The unauthorized use of images not only violates intellectual property rights but also represents unethical conduct."`（未经授权使用图片不仅侵犯知识产权，亦构成不道德行为。）
> * `"Therefore, upon receipt of this letter, we kindly request that you take the following actions immediately within 24 hours:"`（因此，收到本函后，请贵方在 24 小时内立即采取以下行动：）
> * `"1. Please immediately remove all images and videos on your Facebook page for which we hold copyright. Detailed information regarding the infringement can be found in the attached file. (Decompression password: E1)"`（1. 请立即删除贵方 Facebook 主页上我司享有版权的所有图片和视频。有关侵权的详细信息请参阅附件文件。（解压密码：E1））
> * 邮件内嵌伪装 PDF 图标附件卡片：`"Check Point Software Technologies"`
> * `"2. Please cease immediately from promoting or using Check Point Software Technologies content for any purpose without our written permission."`（2. 未经我司书面许可，请立即停止以任何目的推广或使用 Check Point Software Technologies 的内容。）

![阶段 1 实景（报告原图）：假冒 Check Point Software Technologies 法务代表发送的 Facebook 主页版权侵权 24 小时限期清理钓鱼邮件](../../assets/report_screenshots/p1_perm/research-checkpoint-com-83f134612a_f2689ff3.png)

#### 阶段 2：诱导跳转云端链接并输入密码解压伪装侵权证据包

* **行为序列与强迫交互**：
  1. 邮件看似附带了一枚带有红色 PDF 图标的附件文件，实际该链接指向与发件 Gmail 关联的 `appspot.com` 中转地址，进而重定向至 Dropbox 或 Discord 托管页面，下载受密码保护的 ZIP 压缩包（邮件正文中直接给出解压密码，如 `E1`）。
  2. 受害者为避免主页在 24 小时内被起诉或封停，主动下载压缩包并按照邮件提示输入密码解压。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外界面文案，解压口令提示已直接内嵌于阶段 1 邮件正文 `(Decompression password: E1)`。

#### 阶段 3：目录内诱饵文档掩护下诱导双击重命名合法程序触发 DLL 侧载

* **行为序列与强迫交互**：
  1. 解压后的目录通常包含三个文件：一个被重命名以混淆视听的合法可执行文件（原本为 `Launcher.exe`、`AcroLicApp.exe` 或 `AdobeARM.exe`）、一个封装了加壳 Rhadamanthys 载荷的恶意 DLL（`msimg32.dll` 或 `SensApi.dll`），以及一份用于视觉掩护的 Adobe ESPS 或 PDF 诱饵文档。
  2. 受害者双击启动看似申诉/侵权清单启动器的可执行程序后，合法程序正常执行并触发 **DLL 侧载（DLL Side-loading）**，自动加载同目录下的恶意 DLL，随即解包并运行 Rhadamanthys 0.7 组件。
  3. 恶意 DLL 激活后，向用户 `Documents` 目录写入一份体积显著膨胀、伪装为 Firefox 组件的副本 `FirefoxData.dll`（末尾填充空覆盖数据改变文件哈希并试图超出部分杀毒软件扫描大小阈值），同时写入注册表启动项实现持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：进程注入、窃取社媒会话接管商业广告账户与扫描本地钱包助记词

* **行为序列与强迫交互**：
  1. **Rhadamanthys 多阶段加载与窃密**：加载模块注入 `system32` 下的合法系统进程（`credwiz.exe`、`OOBE-Maintenance.exe`、`openwith.exe`、`dllhost.exe` 或 `rundll32.exe`）；Stage 2 执行大量反分析检测后连接 C2 下载隐写于 WAV 音频文件中的 Stage 3 窃密模块集合（含 `coredll.bin`、`KeePassHax.dll`、`imgdat.bin` 等）。
  2. **Ducktail 会话劫持模式**：针对可访问企业 Facebook Business 账户的员工，窃取浏览器 Cookie 并直接利用已通过认证的 Facebook 会话窃取账户资料，绕过常规凭据保护最终劫持受害者拥有足够管理权限的所有 Facebook Business 商业账户，用于经济获利。
  3. **Rhadamanthys 0.7 本地图片 OCR 助记词收割**：Stage 3 主控模块 `coredll.bin` 遍历感染机器全盘图片文件（`BMP`、`JPEG`、`PNG`、`TIFF`、`WMF`），调用 OCR 模块 `imgdat.bin` 结合本地机器学习模型与包含 2,048 个单词的比特币 BIP39 词表 `bip39.txt` 识别截屏或图像中的钱包恢复助记词，实现加密货币资产窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DLL 侧载与体积膨胀绕过（CopyRh(ight)adamantys）**：
  * 合法签名程序与侧载恶意 DLL 配对：`Launcher.exe` → `msimg32.dll`、`AcroLicApp.exe` → `msimg32.dll`、`AdobeARM.exe` → `SensApi.dll`。
  * 持久化副本 `%USERPROFILE%\Documents\FirefoxData.dll` 与初始 DLL 的唯一差异在于末尾追加了大量空覆盖（empty overlay）填充字节，用于变更文件哈希并绕过部分杀毒引擎的文件大小扫描上限。
* **多阶段载荷与 WAV 隐写加载**：
  * Stage 2（XS1 格式及 shellcode）：包含 `dt.x86`、`early.x86`、`early.x64`、`netclient.x86`、`phexec.bin`、`prepare.bin`、`proto.x86`、`stage.x86`、`strategy.x86`、`unhook.bin`、`ua.txt`、`processes.x`。
  * Stage 3（隐藏于 WAV 文件中传输）：包含 XS2 格式 `coredll.bin`（32/64 位）、`taskcore.bin`（32/64 位）、`stubmod.bin`（32/64 位）、.NET 组件 `runtime.dll`、`loader.dll`、`KeePassHax.dll`、Lua 扩展及 OCR 组件 `/bin/amd64/imgdat.bin` 与词典 `/etc/bip39.txt`。
* **Rhadamanthys 0.7 OCR 模块（`ImgDat`）逆向细节**：
  * 虽被作者在公告（2024 年 7 月）宣传为 `"Added AI graphics and PDF recognition to extract phases"`，但 Check Point 逆向确认其并未集成现代大语言/深度学习 AI 引擎，而是采用传统经典机器学习 OCR 流程。
  * 导出函数：`init`（读入 2,048 词官方英语 BIP39 字典 `bip39.txt` 构建链表上下文）、`process`（由 `coredll.bin` 遍历磁盘并按图片扩展名回调过滤）、`delete`（销毁上下文）。
  * 图像处理与阈值匹配：通过 Windows GDI+ 加载位图（内部函数 `read_bitmap_from_image`）将 RGB 压缩为单字节后，在 `extract_text` 中执行二值化阈值增强（调试格式化字符串 `[thresholding] image = %p , (%d , %d)(%d , %d)\n`），交由本地训练的 ML 模型提取单词并比对 BIP39 字典；当提取出至少 12 个词且命中字典不少于 9 个词时返回 `true`。该模型仅能识别常见标准字体，无法识别手写体及深浅混色背景文本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CopyRh(ight)adamantys Campaign: Rhadamanthys Exploits IP Infringement Baits - Check Point Research](https://research.checkpoint.com/2024/massive-phishing-campaign-deploys-latest-rhadamanthys-version)
  * [DUCKTAIL: An infostealer malware targeting Facebook Business accounts - WithSecure](https://www.withsecure.com/en/resources-hub/w-labs/ducktail)
