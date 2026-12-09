# [事件] Noodlophile 假 AI 视频生成页诱导上传图片后下载伪装 ZIP 窃密

* **攻击类型**：社会工程诱导执行与信息窃密（伪造 AI 图生视频平台 + 双后缀可执行文件投递）
* **活跃时间与地区**：2025-05（Morphisec 与 SC Media 披露，Facebook 诱饵贴文可见 `March 31`） · 全球（开发者语言及社媒线索指向越南来源） · 定量指标：仿冒 Facebook 专页矩阵单页粉丝约 `1.9K–3.8K`（SC Media 称近 `4,000`），单条诱饵贴文浏览量超 `62,000` 次（`62K` views、`64` 互动）；核心包装器 `CapCut.exe` 约 `140 MB` 并内嵌约 `275` 个 PE 文件；远端混淆脚本填充约 `10,000` 次无效算式反分析
* **涉事软件与样本**：
  * 仿冒品牌与平台：Luma Dream Machine（Facebook 仿冒专页 `Luma Dreammachine` 蓝标认证、`Luma Dreammachine AI`、`gratistuslibros`）、CapCut（改造版 `445.0`）；签名：WinAuth 自签证书
  * 恶意家族：`Noodlophile Stealer`（MaaS，与 `"Get Cookie + Pass"` 交易关联）、`XWorm`（`Worm 5.2` / `X11Client`）
  * 钓鱼域名与远端 URL：`luma-aidreammachine.com`、`http://lumalabs-dream[.]com/VideoLumaAI.zip`、`https://luma-dreammachine[.]com/LumaAI.zip`、`https://luma-dreammachine[.]com/File_Successful.zip`、`https://luma-aidreammachine[.]com/Creation_Luma.zip`、`https://85.209.87[.]207/sysdi/LDXC10.txt`、`https://85.209.87[.]207/sysdi/randomuser2025.txt`、`http://160.25.232[.]62/bee/bee02_ads.txt`
  * C2 与外传通道：Telegram API `149.154.167.220`（Tokens：`7882816556:AAEEosBLhRZ8Op2ZRmBF1RD7DkJIyfk47Ds`、`7038014142:AAHF3pvRRgAVY5vP4SU6B2YES4BH1LEhtNo`；Chat IDs：`4583668048`、`4685307641`、`4788503251`、`1002565449208`、`1002633555617`）；XWorm 5.2 C2：`103.232.54[.]13:25902`
  * 核心组件与高危行为：压缩包 `VideoDreamAI.zip`、双后缀入口 `Video Dream MachineAI.mp4.         exe`、隐藏系统目录 `5.0.0.1886`、`CapCut.exe`、`AICore.dll`（导出 `cmdhelper`/`wgom`）、`Document.pdf`（Base64 RAR `ppIuqewlq.rar`，解压密码 `TONGDUCKIEMDEVELOPER2025`）、`Document.docx`（`install.bat`）、`meta`（WinRAR 重命名为 `image.exe`/`images.exe`）、`Explorer.bat`、`srchost.exe`；窃取浏览器凭据/Cookie/令牌、加密钱包及注册表自启持久化
  * SHA-256 哈希清单：`5c98553c45c9e86bf161c7b5060bd40ba5f4f11d5672ce36cd2f30e8c7016424` / `67779bf7a2fa8838793b31a886125e157f4659cda9f2a491d9a7acb4defbfdf5`（`VideoDreamAI.zip`）、`11C873CEE11FD1D183351C9CDF233CF9B29E28F5E71267C2CB1F373A564C6A73`（`randomuser2025`）、`18C14DCFB9A54C5359026A5FCBDB3E4BA6CED2628A9CD9AE589BAEDBB29BEAA6`（`Meta`）、`C612A70E6A5C211D888F6032143E8BA8C70C15A5E1EBF17AB59146EB7FB707F1`（`Document.docx`）、`82C0D5C4C405739AEE74B792DCCD7C821A9F06A0F6E389AD57A321ADCC6757A7`（`PpIuqewlq.rar`）、`286076a09f524cc7015f23fb63515b3a30cee070fbc13fbb6f8e9cb1e5ced2ce`（`Successful_Project.zip`）、`32174d8ab67ab0d9a8f82b58ccd13ff7bc44795cca146e61278c60a362cd9e15`（`LumaAI.zip`）、`97927fdaaa8c55ac7c85ae6087a1ea637bb0e43148b3759740eaa75b64c459b2`（`LXC.zip`）、`353f17553a3457c6b77c4ca30505d9307dda9613e2a98ad3e392d2084284b739`（`Successful_Project.zip`）、`6c32460510925289421d1c7af986e00e9ada459f56a423d8b65d6cc57ed053c7`（`Dream_File.zip`）、`86d6dd979f6c318b42e01849a4a498a6aaeaaaf3d9a97708f09e6d38ce875daa`（`File_Generated.zip`）、`8b0ee435928189c98969825e729a014e94b90e1da3af3cfeee1d02374c2bd906`（`Dream_AIFile.zip`）、`C006c6dddb9bfcdbf2790eee4bc77dd09cd63ab5b8e64190a55b9e5b66325d55`（`Luma_Labs.zip`）、`Dc3e9daf25c44eb5d3ad12aa668c6219e8e7031152e1d7d51ee0b889c37ba443`（`Luma_Dream.zip`）、`F9a8b13c56d1074beed40de97920beef2e39086591e961c2c45e25fdd16b4786`（`Dream_LumaFile.zip`）、`Fa0c8f439db570b4206f7c8be497cf91aaf28e41eaffdc70baef904b190387ef`（`Video_DreamAI.zip`）、`934a68ac125cf995662bdd2d76a1d8dd3f107010ce77e21f003ebc581dc025d3`（`Файл,_съдържащ_свързано_видео.zip`）、`a70a211df697c522c6821e526d31bd47697dbe3fa9ddac5d95f921df4313f59`、`e2c8eaf77dca9ed188f12261b9e9052ba0e58d1b9c45d922cbf0f3d00611ea56`（`Urheberrechtsverletzendes_Video_Nummer_11502.zip`）、`Ecf0f68e8cd4683f0bb0e11b575ee2c31ff559abcea8823c54d86fc4b36fd83f`（`Creation_Luma.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社媒仿冒专页集群与 AI 广告引流

* **行为序列与强迫交互**：
  1. 攻击者在 Facebook 搭建多个高仿 AI 视频工具专页（含带有蓝标认证的 `Luma Dreammachine`、`Luma Dreammachine AI` 与 `gratistuslibros`），统一以免费图生视频工具吸引创作者与中小企业用户。
  2. 专页发布带“参考图 vs AI 视频”对比视觉效果的贴文（单条浏览超 62K），在文案与简介中嵌入钓鱼站链接（如 `luma-aidreammachine.com`），诱导用户跳转访问仿冒网站（部分变体仿冒 CapCut）。
* **真实诱骗原话 / 界面文案**：

> **【Facebook 仿冒专页简介与广告贴文原话】**
> * `"CONVERT IMAGE TO VIDEO WITH AI"`（用 AI 将图片转换为视频）
> * `"No expertise needed—just upload and let AI do the magic!"`（无需专业技能——只需上传，让 AI 施展魔法！）
> * `"Just upload your images/videos – AI does the rest!"`（只需上传您的图片/视频——AI 会完成其余工作！）
> * `"Try https://luma-aidreammachine.com now and bring your 3D ideas to life!"`（立即试用 https://luma-aidreammachine.com，让您的 3D 创意成真！）
> * `"Luma Dream AI – Turn Any Idea into Stunning Videos!"`（Luma Dream AI——将任何创意变为惊艳视频！）
> * `"No editing skills needed – just bring your ideas, and Luma Dream AI will do the rest!"`（无需剪辑技能——只需带来您的创意，Luma Dream AI 会完成其余工作！）

![阶段 1 实景（报告原图）：Facebook 搜索结果中多个仿冒 Luma Dream Machine 专页集群](../../assets/report_screenshots/p1_perm/www-morphisec-com-26c2918a67_1d1958ab.png)

![阶段 1 实景（报告原图）：带有蓝标认证的仿冒 Luma Dreammachine 主页与导流链接](../../assets/report_screenshots/p1_perm/www-morphisec-com-26c2918a67_a9be07f8.png)

![阶段 1 实景（报告原图）：仿冒专页发布的图生视频对比诱饵贴文（62K 浏览）](../../assets/report_screenshots/p1_perm/www-morphisec-com-26c2918a67_c089ebf0.png)

#### 阶段 2：假 AI 网页诱导上传素材并渲染伪造进度

* **行为序列与强迫交互**：
  1. 受害者访问高仿 Luma Dream Machine 或 CapCut 网页后，被提示上传本地图片或视频并选择生成选项。
  2. 页面随即播放虚假的加载与渲染进度画面，强化用户对“AI 正在生成专属成片”的期待，降低后续下载防范意识。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 网页诱导访客上传个人图片或视频并等待模拟渲染画面，使其误以为正在使用真实 AI 生成或编辑视频内容（`"prompts users to upload their images or videos, under the impression that they are using real AI to generate or edit content"`）。

#### 阶段 3：下发伪装 ZIP 与双后缀可执行程序诱导运行

* **行为序列与强迫交互**：
  1. 虚假进度完成后，网站提供看似为“处理后视频”的压缩包下载链接（如 `VideoDreamAI.zip`）。
  2. 压缩包内放置利用大量空格掩盖真实后缀的恶意程序 `Video Dream MachineAI.mp4.         exe`（由合法软件 CapCut `445.0` 改造并采用 WinAuth 自签证书签名），同时附带具备隐藏及系统属性的 `5.0.0.1886` 文件夹；用户误认为视频文件双击运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 渲染最后阶段，页面指令用户下载其“已处理完成”的生成视频结果（`"At the final stage, users are instructed to download their 'processed' content."`）。

#### 阶段 4：多层无文件加载、凭据窃密与远控扩展

* **行为序列与强迫交互**：
  1. 双后缀入口定位并启动隐藏目录中的 `CapCut.exe`，拉起内嵌 `.NET` 加载器 `CapCutLoader`（先经多次 ping 校验网络连通性）。
  2. 加载器重命名伪装文件并经 `AICore.dll` 执行解码批处理，利用系统工具解码隐藏 RAR 释放 Python 环境、写入注册表自启项并从远端拉取高度混淆的 Python 脚本 `randomuser2025.txt` 在内存中还原执行。
  3. 最终载荷 `Noodlophile Stealer` 收割浏览器凭据、Cookie、令牌与加密钱包并经 Telegram Bot 回传；部分样本同步部署 `XWorm`（`Worm 5.2`）以维持远程控制与横向渗透。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪装载体与隐藏目录结构**：入口二进制 `Video Dream MachineAI.mp4.         exe` 为 32 位 C++ 程序，通过 WinAuth 证书签名及版本化命名规则（`%d.%d.%d.%d`，如 `5.0.0.1886`）的隐藏系统文件夹隔离调用次级载荷，避免意外触发外部同名文件。
* **巨型多 PE 封装与 DLL 导出口伪装**：`CapCut.exe` 体积膨胀至约 `140 MB` 且内嵌约 `275` 个 PE（多为 `.NET` 程序集），借宿主运行时 API 在内存中加载 `CapCutLoader` 以躲避静态扫描；配套 `AICore.dll` 导出大量空置函数作掩护，仅启用 `cmdhelper`（在加载器侧对应导入 `wgom`）执行外部命令。
* **文档伪装与反解析填充**：`Document.docx` 实为附加 `FF FE` 字节序标记（BOM）的批处理脚本，重命名为 `install.bat` 后清理目录并配合内置 `certutil` 解码伪装为 `Document.pdf` 的 Base64 RAR（`ppIuqewlq.rar`，口令 `TONGDUCKIEMDEVELOPER2025`），再由重命名后的 `meta`（WinRAR）解压释放 `cpython` 环境，最后清理临时文件消除痕迹。
* **AST 反制与内存加载**：远端 `randomuser2025.txt` 头部堆叠约 `10,000` 个无语义 `1 / int(0)` 算式以瘫痪反汇编器与 AST 解析器，核心载荷通过 `base85` 解码、`zlib` 解压与 `marshal` 反序列化直接在内存中执行，免去解包文件落盘；同批投递的 `XWorm` 加载器按主机安全软件栈差异化执行——常规环境使用 `donut` 内存 Shellcode 注入，检测到 Avast 时切换为针对 `RegAsm.exe` 的进程镂空注入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New Noodlophile Stealer Distributes Via Fake AI Video Generation Platforms - Morphisec](https://www.morphisec.com/blog/new-noodlophile-stealer-fake-ai-video-generation-platforms)
  * [Fake image-to-video AI sites deliver novel 'Noodlophile' infostealer - SC Media](https://www.scworld.com/news/fake-image-to-video-ai-sites-deliver-novel-noodlophile-infostealer)
