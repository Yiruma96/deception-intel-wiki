# [事件] MetaStealer 假冒商务甲方发送加密设计需求磁盘映像内藏 PDF 图标应用诱导企业 Mac 用户打开窃取钥匙串案

* **攻击类型**：高危权限诱导 · 假冒商务甲方发送加密需求归档投递未签名 macOS 磁盘映像（`.dmg`）+ PDF 文档图标伪装恶意 `.app` 应用包 + `osascript` 弹窗诱导凭据与钥匙串窃取
* **活跃时间与地区**：2023-03 起首批样本现身 VirusTotal，2023 年夏季激增（近期观测样本上传于 2023-08-27），Apple 于 2023-09-04 所在周将 XProtect 升级至 v2170，SentinelOne 与 Help Net Security 于 2023-09-13 首次披露（博客网页版本标注发布时间 `2024-01-11`） · 面向全球企业 macOS 用户及设计/创意工作室人员 · 报告披露 **14 个恶意 Dropper（`.dmg`/`.zip`）哈希**、**53 个 Intel `x86_64` Mach-O 二进制样本哈希**（其中 **8 个** 6 月与 7 月样本在 XProtect v2170 更新后仍未被检出）、**3 个 C2 域名**、**2 个直连 IP**
* **涉事软件与样本**：
  * **恶意家族**：`MetaStealer`（macOS 平台 Go 语言重度混淆窃密木马，与同名 Windows 家族无关联；另观测到部分变体伪装为 `TradingView`）
  * **伪装商务诱饵与软件文件名（Dropper IoC，SHA-1）**：
    * `AdobeOfficialBriefDescription.dmg`（`00b92534af61a61923210bfc688c1b2a4fecb1bb`）
    * `Adobe Photoshop 2023 (with AI) installer.dmg`（`51e8eaf98b77105b448f4a0649d8f7c98ac8fc66`）
    * `Advertising terms of reference (MacOS presentation).dmg`（`14da5241119bf64d9a7ffc2710b3607817c8df2f`）
    * `AnimatedPoster.dmg`（`c2cd344fbcd2d356ab8231d4c0a994df20760e3e`）
    * `CardGame.dmg`（`5ba3181df053e35011e9ebcc5330034e9e895bfe`）
    * `Conract for paymen & confidentiality agreement Lucasprod.dmg`（`dec16514cd256613128b93d340467117faca1534`；VirusTotal 社区评论提交 SHA-256：`38c907b0d7866bd73308535847f84b491a1adc39ab7cf0e06f3d535f0388560c`）
    * `FreyaVR 1.6.102.dmg`（`d3fd59bd92ac03bccc11919d25d6bbfc85b440d3`）
    * `Matrix.dmg`（`3033c05eec7c7b98d175df2badd3378e5233b5a2`）
    * `OfficialBriefDescription.app.zip`（`345d6077bfb9c55e3d89b32c16e409c508626986`，内部 `BundleId`: `com.officialbriefdescription`）
    * `P7yersOfficialBriefDescription 1.0.dmg`（`35bfdb4ad20908ac85d00dcd7389a820f460db51`）
    * `PDF.app.zip`（`aa40f3f71039096830f2931ac5df2724b2c628ab`）
    * `TradingView.dmg`（`e49c078b3c3f696d004f1a85d731cb9ef8c662f1`）
    * `YoungClass brief presentation Mac 20OS.zip`（`3161e6c88a4da5e09193b7aac9aa211a032526b9`）
    * `YoungSUG(Cover references,tasks,logos,brief)\YoungSUG_Official_Brief_Description_LucasProd.dmg`（`61c3f2f3a7521920ce2db9c9de31d7ce1df9dd44`）
    * 其他观测文件名：`CONCEPT A3 full menu with dishes and translations to English.dmg`、`Brief_Presentation-Task_Overview-(SOW)-PlayersClub.dmg`
  * **开发者 ID 与签名状态**：全部样本均未进行代码签名或临时签名（Gatekeeper 检验返回 `code object is not signed at all` / `rejected: source=no usable signature`），部分变体仅在可执行文件字符串中嵌入开发者标识 `Bourigaultn Nathan (U5F3ZXR58U)`
  * **C2 域名与直连服务器**：`api.osx-mac[.]com`、`builder.osx-mac[.]com`、`db.osx-mac[.]com`；直连 TCP IP `13[.]125.88[.]10:3000`、`13[.]114.196[.]60:3000`
  * **全量 Mach-O Intel `x86_64` 二进制 SHA-1 哈希（53 个）**：`0edd4b81fa931604040d4c13f9571e01618a4c9c`、`13249e30a9918168e79cdb0f097e4b34fbbd891f`、`13bcebdb4721746671e0cbffbeed1d6d92a0cf6c`、`1424f9245a3325c513a09231168d548337ffd698`、`148bc97ff873276666e0c114d22011ec042fb9b9`、`15c377eb5a69f93fa833e845d793691a623f928c`、`166ff1cd47a45e47721bb497b83cc84d8269b308`、`1b3ce71fa42f4c0c16af1b8436fa43ac57d74ce9`、`1cc66e194401f2164ff1cbc8c07121475a570d9f`、`1df31db0f3e5c381ad73488b4b5ac5552326baac`、`1df8ff1fe464a0d9baaeead3c7158563a60199d4`、`1e5319969d6a53efc0ec1345414c62c810f95fce`、`291011119bc2a777b33cc2b8de3d1509ed31b3da`、`2c567a37c49af5bce4a236be5e060c33835132cf`、`33a5043f8894a8525eeb2ba5d80aef80b2a85be8`、`34c7977e20acc8e64139087bd16f0b0a881b044f`、`3589dd0d01527ca4e8a2ec55159649083b0c50a8`、`35c3b735949151aae28ebf16d24fb32c8bcd7e6b`、`35e14d8375f625b04be43019ccb8be57656b15cf`、`394501f410bd9cb4f4432a32b17348cdde3d4157`、`47620d2242dfaf14b7766562e812b7778a342a48`、`57c2302c30955527293ed90bfaf627a4132386fb`、`65de53298958b4f137c4bd64f31f550dd2199c36`、`70625f621f91fd6b1a433a52e57474316e0df662`、`78e8f9a93b56adc8e030403ba5f10f527941f6ae`、`80c83e659c63c963f55c8add4bf62f9bec73d44e`、`816fdf1fd9cf9aff2121d1b59c9cca38b5e4eb9d`、`86eb7c6a4d4bec5abeb6b44e0506ab0d5a96235d`、`8dfeda030bd3b38592b29d633c40e041d5f3331d`、`8ec57c1b1b5409cadb99b050c3c41460d4c7fea8`、`8f211c0ef570382685d024cc8e6e8acd4a137545`、`90d7f8acf3524fcb58c7d7874a5b6e8194689b1a`、`92b178817a6c9ad22f10b52e9a35a925a3dc751b`、`a54c9906d41b04b9daf89c2e6eb4fdd54d0eae39`、`a8724eb5f9f8f4607b384154f0c398fce207259e`、`b51d7482d38dd19b2cb1cd303e39f8bddf5452ac`、`bd6b87c6f4f256fb2553627003e8bce58689d1d8`、`bdd4ce8c2622ddcf0888e05690c8b3d1a8c83dae`、`be1ac5ed5dfd295be15ba5ed9fbb69f10c8ec872`、`c37751372bb6c970ab5c447a1043c58ce49e10a5`、`c4d9272ef906c7bf4ccc2a11a7107d6b7071537b`、`c5429b9b4d1a8e147f5918667732049f3bd55676`、`caf4fb1077cea9d75c8ae9d88817e66c870383b5`、`cf467ca23bdb81e008e7333456dfceb1e69e9b8a`、`cfa56e10c8185792f8a9d1e6d9a7512177044a8b`、`d7de135a03a2124c6e0dfa831476e4069ebfba24`、`dbf0983b29a175ebbcf7132089e69b3999adeca7`、`dfd5adb749cbc5608ca915afed826650fcb0ff05`、`e5cfc40d04ea5b1dac2d67f8279c1fd5ecf053f6`、`f6f09ecc920eb694ed91e4ec158a15f1fb09f5dd`、`f93dd5e3504fe79f7fcd64b55145a6197c84caa2`、`f97e22bad439d14c053966193fdfdec60b68b786`、`fce7a0c00bfed23d6d70b57395e2ec072c456cba`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充商务甲方长期接洽后投递加密压缩包）

* **行为序列与强迫交互**：
  1. 不同于常见的通过 BT 种子站、破解软件站或搜索引擎恶意广告广泛撒网，MetaStealer 攻击者专门锁定企业 Mac 用户与创意设计人员，主动**冒充商业设计项目客户（fake client）**展开一对一定向社工接触。
  2. 据一名 VirusTotal 受害者公开披露的遭遇细节，自称甲方的联系人先与受害者围绕设计业务持续洽谈工作约一周以建立信任，随后向其发送一个**带解压密码的 ZIP 压缩包**（声称内含商业项目需求书、设计任务简述或付款保密协议等材料）；另有部分变体借助 `Adobe Photoshop 2023 (with AI) installer.dmg` 或 `TradingView.dmg` 名义投递。
* **真实诱骗原话 / 界面文案**：原文未直接引述施害方在聊天软件中发送的具体对话原文；以下为据受害者提交描述与样本命名还原的施害方伪装说辞及载体命名：

> **【原文转述话术】**
> * 施害方冒充设计需求甲方与目标员工连续洽谈项目约一周，随后发来带解压密码的 ZIP 压缩包，借口包内为待签署或审阅的项目任务需求书、广告条款演示文稿、工作说明书（SOW）或付款保密协议（`Conract for paymen & confidentiality agreement Lucasprod.dmg`）。

#### 阶段 2：诱导进入与挂载（解压密码 ZIP 并挂载含 PDF 图标伪装应用的 DMG）

* **行为序列与强迫交互**：
  1. 受害者使用攻击者提供的密码解压 ZIP 后，获得 `.dmg` 磁盘映像（如 `Advertising terms of reference (MacOS presentation).dmg`、`Brief_Presentation-Task_Overview-(SOW)-PlayersClub.dmg`、`YoungSUG_Official_Brief_Description_LucasProd.dmg`、`AdobeOfficialBriefDescription.dmg`）或 `.app.zip` 归档（`OfficialBriefDescription.app.zip`、`PDF.app.zip`）。
  2. 受害者在 macOS 中挂载 `.dmg` 映像后，卷内仅包含一个构建极简的 `.app` 应用程序包（由 `Contents/Info.plist`、`Contents/Resources` 图标目录与 `Contents/MacOS` 可执行目录三部分构成）。该 `.app` 将自身图标替换为 **PDF 文档图标**（如 `Resources/OBD.png`）并采用极具误导性的文档类命名（如 `PDF.app`、`OfficialBriefDescription.app`），诱导受害者误将其当作正常 PDF 合同或项目简报双击打开。（注：该受害者因挂载后识破其本质为伪装成 PDF 的 `.app` 应用而及时停止打开。）
* **真实诱骗原话 / 界面文案**：

> **【磁盘映像与伪装文档应用名称】**
> * `"Advertising terms of reference (MacOS presentation).dmg"`（广告需求条款（macOS 演示文稿）.dmg）
> * `"CONCEPT A3 full menu with dishes and translations to English.dmg"`（CONCEPT A3 完整菜单及英文翻译.dmg）
> * `"Brief_Presentation-Task_Overview-(SOW)-PlayersClub.dmg"`（简报演示-任务概览-(SOW)-PlayersClub.dmg）
> * `"YoungSUG_Official_Brief_Description_LucasProd.dmg"`（YoungSUG 官方需求简述 LucasProd.dmg）
> * `"Conract for paymen & confidentiality agreement Lucasprod.dmg"`（付款与保密协议合同 Lucasprod.dmg）
> * `"AdobeOfficialBriefDescription.dmg"` / `"Adobe Photoshop 2023 (with AI) installer.dmg"` / `"TradingView.dmg"` / `"OfficialBriefDescription.app.zip"` / `"PDF.app.zip"`

#### 阶段 3：端内强迫交互（诱导用户手动绕过 Gatekeeper 拦截并触发 `osascript` 提示）

* **行为序列与强迫交互**：
  1. 由于监测到的所有 MetaStealer 样本均**完全没有代码签名**（既无有效 Apple 公证签名，也未使用临时 ad hoc 签名），仅部分样本在二进制内部保留了开发者 ID 字符串 `Bourigaultn Nathan (U5F3ZXR58U)`；因此直接双击时会被 macOS Gatekeeper 与 OCSP 校验直接拦截（显示签名无效/拒绝）。攻击者需在社工对话中引导或劝说受害者手动放行未签名应用。
  2. 此外，已捕获样本全部为单架构 Intel `x86_64` 二进制，在 Apple Silicon（M1/M2）Mac 上运行时会触发 Rosetta 2 转译环境；当载荷被放行执行后，还会调用 **`osascript`**（AppleScript）向受害者弹出伪造的错误对话框或交互提示，掩盖后台正在运行的窃密进程。
* **真实诱骗原话 / 界面文案**：原文未披露攻击者劝说绕过 Gatekeeper 的逐字话术及 `osascript` 弹窗的逐字文本。

![阶段 3 实景（报告原图）：OfficialBriefDescription.app 最小化应用包结构、未签名被 Gatekeeper 拒绝状态与 x86_64 Mach-O 属性检验输出](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-f50cd51be7_2498bf57.png)

#### 阶段 4：窃密与外传（提取 macOS 钥匙串、保存密码、商业文件及 Telegram/Meta 数据）

* **行为序列与强迫交互**：
  1. 位于 `Contents/MacOS/` 下的重度混淆 Go 窃密主程序启动运行，执行内置的钥匙串提取（exfiltrating the keychain）、浏览器与系统已保存密码抽取（extracting saved passwords）以及本地商业文档抓取（grabbing files）功能。
  2. 部分 MetaStealer 变种还内置了专门针对 **Telegram 会话与 Meta 服务数据** 的定向采集方法。
  3. 窃取数据经网络通道发送至攻击者控制的后台域名 `api.osx-mac[.]com`（接口路径包括 `/api/collections/victims/records` 与 `/chainbreaker`）、`builder.osx-mac[.]com`、`db.osx-mac[.]com`，或直接向 `13[.]125.88[.]10`、`13[.]114.196[.]60` 的 `3000` 端口发起外联 TCP 连接。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段前端附加弹窗或诱导话术。

---


![阶段 3 实景（报告原图）：MetaStealer 挂载后的 OfficialBriefDescription 磁盘镜像窗口，应用包伪装为 PDF 图标并引导拖入 Applications](../../../../assets/report_screenshots/p1_perm/www-sentinelone-com-f50cd51be7_cd499e3a.png)

### 真实样本静态逆向与代码对抗特征

* **最小化 macOS 应用包构造（`OfficialBriefDescription.app` 实样特征）**：
  * `Info.plist` 核心字段：`Bundle Name: OfficialBriefDescription`、`Display Name: Not found`、`Minimum OS Version: 10.13.0`、`BundleId: com.officialbriefdescription`
  * 目录结构：仅包含最小可运行要素 `Contents/Info.plist`、`Contents/Resources/OBD.png`（伪装图标）与 `Contents/MacOS/officialbriefdescription`（恶意载荷）
  * 签名检验输出：`OfficialBriefDescription.app: code object is not signed at all`、`SIGNATURE STATUS: OfficialBriefDescription.app: rejected / source=no usable signature`
  * 二进制格式：`Mach-O 64-bit executable x86_64`（M1/M2 设备依赖 Rosetta 2 运行）
* **Go 语言重度混淆特征**：
  * 主程序由 Go 语言编译并剥离了 Go Build ID，同时对函数符号名进行混淆（风格接近混淆后的 Sliver 与 Poseidon 恶意代码，研判使用了 `garble` 或同类 Go 混淆器）。
  * 尽管函数名被混淆，逆向仍可辨识出 `main.main` 入口下的钥匙串读取、密码抽取与文件窃取任务，以及部分样本中针对 Telegram 和 Meta 的特定方法；同时通过 `osascript` 调用展示前端错误提示（该机制与同期 Atomic Stealer 相似，但代码与基础设施重叠极少）。
* **C2 服务端 API 探测与逃逸特征**：
  * `https[:]//api.osx-mac[.]com/api/collections/victims/records` 返回 PocketBase 风格分页 JSON：`{"page":1,"perPage":30,"totalItems":0,"totalPages":0,"items":[]}`；另一端点 `http[:]//api.osx-mac[.]com/chainbreaker` 对应 macOS 钥匙串分析/破解模块关联路径。
  * **XProtect 漏报情况**：Apple 于 2023 年 9 月 4 日所在周发布的 XProtect v2170 仅覆盖部分变种，以下 8 个 2023 年 6–7 月出现的 `x86_64` Mach-O 样本在更新后仍未被 XProtect 检出（SHA-1）：`1df8ff1fe464a0d9baaeead3c7158563a60199d4`、`1e5319969d6a53efc0ec1345414c62c810f95fce`、`2c567a37c49af5bce4a236be5e060c33835132cf`、`57c2302c30955527293ed90bfaf627a4132386fb`、`b51d7482d38dd19b2cb1cd303e39f8bddf5452ac`、`c37751372bb6c970ab5c447a1043c58ce49e10a5`、`c5429b9b4d1a8e147f5918667732049f3bd55676`、`fce7a0c00bfed23d6d70b57395e2ec072c456cba`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS MetaStealer: New Family of Obfuscated Go Infostealers Spread in Targeted Client Lures - SentinelOne](https://www.sentinelone.com/blog/macos-metastealer-new-family-of-obfuscated-go-infostealers-spread-in-targeted-attacks)
  * [MetaStealer Malware Targeting Enterprise macOS Users via Fake Brief DMGs](https://www.helpnetsecurity.com/2023/09/13/macos-malware-enterprise-users)
* [Official Guide: How To Identify Scams on Upwork - Upwork](https://www.upwork.com/resources/upwork-scams)
