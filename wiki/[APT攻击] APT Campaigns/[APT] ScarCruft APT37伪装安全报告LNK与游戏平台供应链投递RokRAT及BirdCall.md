# [APT] ScarCruft APT37伪装安全报告LNK与游戏平台供应链投递RokRAT及BirdCall

* **攻击类型**：APT 鱼叉式快捷方式投递与多平台供应链投毒（Spear-Phishing Oversized LNK / HWP OLE & Gaming Platform Supply-Chain Attack）— 利用巨型 LNK 自切片释放“诱导文档 + 批处理 + PowerShell + RokRAT/Shellcode”，针对网络安全从业者投递伪装 Kimsuky 威胁分析报告的 `news.lnk` / `inteligence.lnk`，并篡改延边主题游戏平台 Windows 客户端与 Android 游戏安装包投递跨平台后门 `BirdCall`
* **活跃时间与地区**：2023 年 11 月 16 日（HWP 市场分析诱饵）至 2023 年 12 月 13 日（人权研讨会压缩包鱼叉）、2024 年底起持续至 2026 年 5 月（游戏平台供应链投毒与多态 LNK 实样持续捕获） · 韩国学术界与涉朝媒体机构、全球网络安全研究人员，以及中国延边地区朝鲜族群体（疑似重点关注脱北者与流亡人士） · 2023 年 12 月鱼叉压缩包内含 9 个伪装研讨会文档（其中 2 个超过 48 MB 的恶意 LNK）；Android 版 `BirdCall` 在数月内持续迭代并至少部署了 7 个不同版本；2026 年 3 月在野样本 `c07e0f01` 单文件体积达 `778,120` 字节（759.8 KB）实现四段自切片
* **涉事软件与样本**：
  * **威胁组织别名**：ScarCruft / APT37 / InkySquid / Reaper
  * **恶意家族与后门**：`RokRAT`（利用合法云盘 pCloud、Yandex Cloud 充当 C2）、`BirdCall`（Windows 版始见于 2021 年；Android 版至少部署 7 个版本）
  * **鱼叉诱饵与供应链载体**：
    * 假韩国人权研讨会压缩包 `December 13th announcement.zip`（发件邮箱 `kirnchi122[@]hanmail.net`，伪装韩国朝鲜研究所 INKS），内含 7 份良性 `.hwp`/`.pptx` 与 2 个图标伪装为 `C:\Program Files (x86)\Hnc\Office 2018\HOffice100\Bin\Hwp.exe` 的巨型 LNK：`3. 이윤식 북한인권법 실행방안 북한인권재단 출범 중심.lnk`（SHA-1 `8951F3EB2845C0060E2697B7F6B25ABE8ADE8737`）与 `8. 이도건 북한연구소 토론회.lnk`（SHA-1 `4024A9B0C0F19A33A3C557C7E220B812EE6FDD17`），伴生 `%Public%\111223.bat`（SHA-1 `B91B318A9FBB153409A846BF173E9D1BD0CC4DBF`）、`public.dat`（SHA-1 `88DB1E2EFBB888A97A530C8BEF8CA104CEAAB80C`）、`myprofile[.]zip`（SHA-1 `D9AC0CC6D7BDC24F52878D3D5AC07696940062D0`）
    * 假威胁情报报告 LNK 测试/预演载荷：`inteligence.lnk`（SHA-1 `0ED884A3FC5C28CDB8562CD28993B30991681B0A`，释放 `inteligence.pdf` 假报告并拉取 `story.txt` 弹出 `notepad.exe` 验证执行链）与全武器化 `news.lnk`（SHA-1 `9E0C6A067AAB113E6A4B68299AB3B9D4C36FC330`，内嵌 RokRAT Shellcode 与 `story3.txt`），诱饵均为韩国安全厂商 Genians 2023 年 10 月发布的韩文 Kimsuky 威胁情报公开报告（SHA-1 `7C4E37E0A733B5E8F0F723CCA2A9675901527DC4`）
    * 2023 年 11 月恶意 HWP/Office 诱饵：`조선 시장 물가 분석(회령).hwp`（SHA-1 `B23A3738B6174F62E4696080F2D8A5F258799CE5`）、`조선 시장 물가 분석(신의주).hwp`（SHA-1 `FBF4D8C7418B021305317A185B1B3534A2E25CC8`），发件邮箱 `c039911[@]daum.net`；同批关联 HWP/Office SHA-1：`e9df1f28cfbc831b89a404816a0242ead5bb142c`、`2f78abc001534e28eb208a73245ce5389c40ddbe`、`e46907cfaf96d2fde8da8a0281e4e16958a968ed`、`39c97ca820f31e7903ccb190fee02035ffdb37b9`、`577c3a0ac66ff71d9541d983e37530500cb9f2a5`
    * 面向中国延边地区朝鲜族用户的被篡改传统游戏平台（Windows 客户端更新投放 RokRAT → BirdCall；官方网页直链分发的特洛伊木马化 Android 游戏 APK，未上架 Google Play）
  * **C2 与关联基础设施**：`nav[.]offlinedocument[.]site`、`app[.]documentoffice[.]club`、GitHub 钓鱼域 `instantreceive[.]org` 及同批 Cherry Servers VPS IP（`84.32.129[.]32`、`84.32.131[.]30`、`84.32.131[.]50`、`84.32.131[.]59`、`84.32.131[.]66`、`84.32.131[.]87`、`84.32.131[.]104`）；云盘 C2：`pCloud`、`Yandex Cloud`
  * **本地归档实样 SHA-256**：`c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5`（`778,120` 字节多态自切片 LNK，已入库 `样本总库_All_Samples`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高针对性专业诱饵投递与游戏平台供应链篡改

* **行为序列与强迫交互**：
  1. **案例一：假冒朝鲜研究所与同日人权研讨会鱼叉邮件（2023 年 12 月 13 日，SentinelLABS）**：攻击者使用 `kirnchi122[@]hanmail.net` 冒充韩国朝鲜研究所（INKS）成员，向韩国高校涉朝事务专家及媒体从业者发送韩文钓鱼邮件。为营造时效性与真实感，邮件声称附带当天（12 月 13 日）召开的人权专家讨论会资料压缩包 `December 13th announcement.zip`（韩文机翻），内含 9 个以数字编号排序的朝鲜人权主题文件——其中 7 个为正常的 `.hwp`/`.pptx` 文档，混入 2 个体积超过 48 MB 且刻意伪装成韩文文字处理器图标（`Icon location` 指向 `Hwp.exe`）的恶意 `.lnk` 文件（3 号与 8 号文件）。
  2. **案例二：面向安全研究员的 Kimsuky 威胁情报假报告测试链（SentinelLABS）**：攻击者制作 `inteligence.lnk` 与武器化 `news.lnk`，将韩国安全公司 Genians 于 2023 年 10 月末公开的韩文 Kimsuky 威胁研究报告嵌入作为诱饵 PDF，旨在精准诱骗威胁情报研究员、网络安全政策机构与防御从业者点击，以窃取非公开威胁情报与防御策略。
  3. **案例三：物理隔离/高安全环境多态 LNK 实样（2026 年 3 月本地实样 `c07e0f01`）**：投递 `778,120` 字节巨型 `.lnk` 快捷方式（标注面向 `Air-Gapped` 物理隔离场景），文件自身尾部拼接完整引导脚本、核心执行体与掩护文档，支持零外联脱网触发。
  4. **案例四：延边主题游戏平台多平台供应链投毒（2024 年末–2026 年 5 月，ESET）**：ScarCruft 入侵一个专门面向中国延边地区朝鲜族用户的传统棋牌/电子游戏平台官网。一方面篡改该平台 Windows 客户端更新流程；另一方面将网站网页直接提供下载的 Android 游戏 APK 特洛伊木马化（不在 Google Play 上架，用户从浏览器单页主动下载并安装）。
  5. **早期关联铺垫（2023 年 11 月 16 日）**：同一批受害者此前曾收到来自 `c039911[@]daum.net` 同样冒充朝鲜研究所的邮件，附件为 `조선 시장 물가 분석(회령).hwp` 与 `조선 시장 물가 분석(신의주).hwp`（朝鲜会宁/新义州市场物价分析），诱导用户双击文档内的压缩 OLE 对象触发向 `nav[.]offlinedocument[.]site` 的回连。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼压缩包内诱饵文件清单与韩文原题（SentinelLABS 披露）】**
> * `3. 이윤식 북한인권법 실행방안 북한인권재단 출범 중심.lnk`（直译：“3. 李润植 朝鲜人权法实施方略——以成立朝鲜人权财团为中心.lnk”）
> * `8. 이도건 북한연구소 토론회.lnk`（直译：“8. 李道建 朝鲜研究所讨论会.lnk”）
> * 同包混杂正常文档：`1. 전영선 북한 주민 정보접근권 강화방안.hwp`（“1. 全英善 加强朝鲜居民信息获取权方案”）、`2.이상용 반동사상문화배격법과 정보 유입 활동의 변화.pptx`（“2. 李相勇 反动思想文化排斥法与信息流入活动的变化”）、`6. 이종겸 북한인권 토론회 토론문.hwp`（“6. 李钟谦 朝鲜人权讨论会发言稿”）等 7 份真实主题文件
> * `조선 시장 물가 분석(회령).hwp` / `조선 시장 물가 분석(신의주).hwp`（市场物价分析诱饵文档）
>
> **【原文转述话术】**
> * SentinelLABS 指出，2023 年 12 月 13 日的钓鱼邮件冒充韩国朝鲜研究所成员，声称附件 `December 13th announcement.zip` 系当天（12 月 13 日）召开的人权专家讨论会演示材料；`inteligence.lnk` 与 `news.lnk` 则以韩国 Genians 发布的 Kimsuky 公开韩文研究报告作为视觉诱饵吸引安全从业者打开。

#### 阶段 2：双击快捷方式自切片提取真实文档掩护与脚本绕过检测

* **行为序列与强迫交互**：
  1. **经典 48 MB LNK 偏移切片链（2023 年 12 月）**：受害者双击看似 HWP 文档的 `.lnk` 后，内嵌 PowerShell 代码首先按精确文件大小定位当前执行的 LNK 文件，依据硬编码偏移量从自身尾部切出并落地三件资产：真诱饵文档（HWP/HWPX 格式，其中 HWPX 元数据留有创建者假名 `bandi`）、批处理脚本 `%Public%\111223.bat` 以及 `%Public%\public.dat`。随后立即打开真诱饵文档展示给受害者分散注意力，同时执行 `111223.bat` 并删除原始 `.lnk` 销毁痕迹。
  2. **魔数定位免批处理演进链（`inteligence.lnk` 与 `news.lnk`）**：为规避安全社区已披露的“按文件大小定位 + 释放 `.bat` + 外置 `.ps1`”检测特征，新版 LNK 改用**按自身文件名定位**并通过搜索字节魔数 `50 4b 03 04`（ZIP/HWPX/PDF 容器标记）提取并打开诱饵 PDF（如 Genians 的 Kimsuky 报告 `inteligence.pdf`），同时省略了批处理中间环节。
  3. **多态自切片与通配符定位链（2026 年 3 月 `c07e0f01`）**：LNK 命令行先通过 `dir C:\Windows\System32\WindowsPowerShell\v1.0\*owershell.exe /s /b | findstr /v /i "ise"`（及探测 `SysWOW64`/`System32` 分支）动态查找 `powershell.exe` 绕过字面关键字审计；随后自检精确字节长度 `$targetSize = 778120`，依序从尾部切出 `$batSize = 521`（引导批处理）、`$scriptSize = 1497`（PS 脚本）、`$exeSize = 756478`（主载荷参数）及 `$decoySize = 13329`（按自身文件名去除 `.lnk` 后还原展示的掩护文档）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增界面文案（直接呈现提取出的 HWP/PDF 正常报告首页，如 Genians《Kimsuky 威胁情报报告》韩文封面）。

#### 阶段 3：后台解码载荷、供应链更新投毒与跨平台后门部署

* **行为序列与强迫交互**：
  1. **云盘下载与首字节 XOR 解密执行（2023 年 12 月）**：`111223.bat` 拉起 `%Public%\public.dat`，解码并执行其中嵌套的十六进制编码 PowerShell 脚本；该脚本进一步从主流公共云盘下载 `myprofile[.]zip`，直接取文件首字节作为 XOR 密钥完成解密，并在独立线程中于内存注入执行部署 `RokRAT` 后门的 Shellcode。在 `news.lnk` 演进版中，攻击者进一步将十六进制编码的 `story3.txt` 与武器化 RokRAT Shellcode 直接内嵌于 LNK 文件内部以减少外联下载特征。
  2. **游戏平台客户端篡改与 RokRAT → BirdCall 二级部署（ESET 披露）**：在被攻陷的延边游戏平台上，Windows 客户端通过恶意软件更新机制先感染 `RokRAT` 后门，再由 `RokRAT` 下发部署功能更为复杂的二级后门 `BirdCall`；而在 Android 端，用户从官网下载安装的被木马化游戏 APK 直接内置了 Android 版 `BirdCall`（ESET 追踪到至少 7 个渐进开发版本）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段恶意弹窗文案（游戏平台通过伪装常规客户端更新与正常游戏安装包静默植入）。

#### 阶段 4：合法云盘伪装 C2 通信与全量隐私/情报窃密

* **行为序列与强迫交互**：
  1. **合法云服务 C2 隐蔽通信（RokRAT & BirdCall）**：`RokRAT` 与 Windows 版 `BirdCall` 均利用 `pCloud`、`Yandex Cloud`、`Dropbox` 等合法公有云存储服务或被攻陷网站充当命令与控制（C2）信道，使恶意指令轮询与数据回传混杂在正常 HTTPS 云盘流量中。
  2. **Windows 与 Android 全维度窃密**：
     - **Windows 版 `RokRAT` / `BirdCall`**：执行屏幕截图、记录键盘敲击与剪贴板内容、窃取账号凭据与本地敏感文档、执行远程 Shell 命令并回传战略情报（涉朝政治/人权研究资料或网络安全防御策略）。
     - **Android 版 `BirdCall`**：实现 Windows 端核心能力的移动移植子集，持续窃取受害者手机通讯录、SMS 短信、通话记录、文档、媒体文件与加密私钥，并支持远程静默截屏与开启麦克风录制周围环境语音。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方文案。

---

### 真实样本静态逆向与代码对抗特征

1. **巨型 LNK 自切片与防检测演进（SentinelLABS & 本地实样 `c07e0f01`）**
   * **2023 年 12 月版本（`8. 이도건 북한연구소 토론회.lnk`）**：超过 48 MB，PowerShell 依据精确文件体积定位自身并通过硬编码偏移提取诱饵文档、`111223.bat` 与 `public.dat` 至 `%Public%`，执行后自删 `.lnk`；外联下载 `myprofile[.]zip` 后以首字节作为单字节 XOR 密钥解码 Shellcode 并在线程中执行。
   * **测试演进版本（`inteligence.lnk` / `news.lnk`）**：改用文件名定位自身，搜索 `50 4b 03 04` 字节特征定位内嵌诱饵文件起始位置，去除 `.bat` 与独立外部 `.ps1` 中间落地文件；`news.lnk` 将武器化 RokRAT Shellcode 直接内嵌于 LNK 尾部。
   * **本地实样 `c07e0f01`（`778,120` 字节，SHA-256 `c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5`）静态字节核验**：
     - 命令行探测 `SysWOW64`/`System32` 分支（含通配符 `*owershell.exe` 与 `findstr /v /i "ise"` 过滤），并显式配置 TLS 1.2（`[Net.ServicePointManager]::SecurityProtocol` 设为 `3072`）；
     - 内含四段精准体积切片参数（`$targetSize = 778120; $batSize = 521; $scriptSize = 1497; $exeSize = 756478; $decoySize = 13329;`）以及 Win32 P/Invoke 同步等待调用（`$fried3sd23::WaitForSingleObject($handle, 1000*500)`）。
2. **基础设施与文档元数据溯源指纹（SentinelLABS）**
   * **域名停放轮转手法**：在 Namecheap 注册域名（如 `offlinedocument[.]site`、`documentoffice[.]club`、`instantreceive[.]org` 等），平时停放在 Namecheap 默认 IP，仅在实际发动钓鱼或载荷投递的 1–2 天内切换解析至立陶宛 Cherry Servers VPS（`84.32.131[.]87`、`84.32.131[.]104` 等），行动结束立即切回停放状态以规避安全遥测追踪。
   * **制作者元数据线索**：2023 年 12 月 HWPX 诱饵文档残留创建者假名 `bandi`（韩语意为“萤火虫”，与 Kimsuky 历史邮箱 `bandi00413[@]daum.net` 及域名 `one.bandi[.]tokyo` 存在命名重叠）；11 月 HWP 压缩 OLE 对象内嵌 `nav[.]offlinedocument[.]site/capture/parts/you?view=...` 及 `app[.]documentoffice[.]club/...` 请求参数，元数据 `Last Saved By` / `Author` 出现 `dailynk_001` / `dailynk01`（指向其长期重点侦察/仿冒目标 Daily NK）与 `Moo`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: ScarCruft Supply-Chain Espionage](https://www.eset.com/me/about/newsroom/press-releases/press-releases/north-korea-aligned-apt-group-scarcruft-compromises-gaming-platform-in-supply-chain-espionage-attack-eset-research-finds)
  * [SentinelLABS: ScarCruft LNK & RokRAT Targeting Researchers](https://www.sentinelone.com/labs/a-glimpse-into-future-scarcruft-campaigns-attackers-gather-strategic-intelligence-and-target-cybersecurity-professionals)
* **真实下载样本**：
  * **样本 1（Air-Gapped 778,120 B 四段自切片多态 LNK）**：SHA-256 `c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5`（MalwareBazaar 实样） | 样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/APT37_(ScarCruft_ROKRAT)_c07e0f01e39a_c07e0f01e39ae74667d3014904706b50effd1f3cb75e8130eb57729d38589ad5.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/APT37_(ScarCruft_ROKRAT)_c07e0f01e39ae746.lnk`
