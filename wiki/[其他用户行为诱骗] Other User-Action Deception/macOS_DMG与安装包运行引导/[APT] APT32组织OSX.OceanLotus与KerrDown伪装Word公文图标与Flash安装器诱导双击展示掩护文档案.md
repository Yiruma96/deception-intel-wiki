# [APT] APT32组织OSX.OceanLotus与KerrDown伪装Word公文图标与Flash安装器诱导双击展示掩护文档案

* **攻击类型**：国家级 APT 鱼叉钓鱼与多平台恶意投递（Office Active MIME 宏诱饵文档、合法旧版 Word DLL 侧加载劫持、伪造 Adobe Flash Player 安装包及恶意 Word 文档投递 macOS 后门）
* **活跃时间与地区**：`KerrDown` 样本编译时间戳最早可追溯至 2018 年 3 月（报告于 2019 年 2 月 1 日发布）；`OSX.OceanLotus` macOS 家族相关披露跨度覆盖 2016 年至 2025 年 · 起源于东南亚（工作时段特征集中于 GMT+7 周一至周五 9:00–18:00，高度指向越南及周边地区），主要活跃于亚太（APAC）及全球范围，定向攻击越南本土或使用越南语的个人、私营多行业企业、外国政府机构、人权组织、媒体机构、科研院所、海事建设公司及异见人士；Unit 42 报告共披露 7 个诱饵文档哈希、1 个 RAR 压缩包哈希、50 个 `KerrDown` DLL 哈希与 19 个 C2 域名
* **涉事软件与样本**：
  * **恶意家族与二阶段载荷**：`OSX.OceanLotus`（`osx.oceanlotus`，macOS 后门）、`KerrDown`（APT32 定制下载器 DLL）、`Cobalt Strike Beacon`（内存加载的最终远控载荷）
  * **伪装载体与诱饵文件**：伪造 `Adobe Flash Player` 安装器（macOS Application Bundle 伪装 Adobe Flash 更新）、恶意 Microsoft Word 文档（包括 Active MIME 格式诱饵文档 `test.doc` 等）、越南语命名 RAR 压缩包 `Don khieu nai.rar`（意为“投诉信”，内含重命名为 `Noi dung chi tiet don khieu nai gui cong ty.exe` 的正版 Microsoft Word 2007 可执行程序与侧加载恶意组件 `wwlib.dll`）
  * **落地释放路径与导出函数**：`Users\Administrator\AppData\Roaming\main_background.png`（实际为宏解码落地的 `KerrDown` PE DLL）；`wwlib.dll` 导出函数 `FMain`
  * **载荷下载 URL 与 User-Agent**：
    * 32 位系统：`https://syn.servebbs[.]com/kuss32.gif`（User-Agent：`Mozilla/5.0 (Windows NT 10.0; Win32; x32; rv:60.0)`）
    * 64 位系统：`https://syn.servebbs[.]com/kuss64.gif`（User-Agent：`Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:60.0)`）
    * 侧加载三阶段远端载荷：`https://cortanasyn[.]com/Avcv`
  * **C2 域名（Unit 42 披露全量清单）**：`https://b.cortanazone[.]com`（Cobalt Strike Beacon 硬编码 C2）、`theme[.]blogsite[.]org`、`cortana[.]homelinux[.]com`、`word[.]webhop[.]info`、`work[.]windownoffice[.]com`、`cortanasyn[.]com`、`e[.]browsersyn[.]com`、`syn[.]servebbs[.]com`、`service[.]windown-update[.]com`、`check[.]homeip[.]net`、`outlook[.]updateoffices[.]net`、`mail[.]fptservice[.]net`、`office[.]windown-update[.]com`、`cortanazone[.]com`、`beta[.]officopedia[.]com`、`videos[.]dyndns[.]org`、`service[.]serveftp[.]org`、`syn[.]browserstime[.]com`、`check[.]webhop[.]org`、`ristineho[.]com`
  * **样本 SHA-256 哈希**：
    * **RAR 侧加载投递归档**：`040abac56542a2e0f384adf37c8f95b2b6e6ce3a0ff969e3c1d572e6b4053ff3`
    * **诱饵文档（Lure Docs，共 7 个）**：`73dcbcc47d6bd95dcf031ebbd34ac42301a20ee1143ac130b405e79b4ba40fc8`、`89e19df797481ae2d2c895bcf030fe19e581976d2aef90c89bd6b3408579bfc3`、`a4a066341b4172d2cb752de4b938bf678ceb627ecb72594730b78bd05a2fad9d`、`8bf22202e4fd4c005afde2266413cba9d1b749b1a2d75deac0c35728b5eb3af8`、`df8210d20c5eb80d44ba8fa4c41c26c8421dcb20168e4f796e4955e01ebc9e13`、`94fab926b73a6a5bc71d655c8d611b40e80464da9f1134bfce7b930e23e273ab`、`4321a9f95901a77b4acfbaef3596cf681712345e1cbd764873c6643fe9da7331`
    * **KerrDown DLLs（共 50 个）**：`4a0309d8043e8acd7cb5c7cfca95223afe9c15a1c34578643b49ded4b786506b`、`4b431af677041dae3c988fcc901ac8ec6e74c6e1467787bf099c4abd658be5be`、`4bc00f7d638e042da764e8648c03c0db46700599dd4f08d117e3e9e8b538519b`、`4e2f8f104e6cd07508c5b7d49737a1db5eeba910adfdb4c19442a7699dc78cfc`、`4e791f2511c9bd3c63c8e37aa6625d8b590054de9e1cca13a7be2630bc2af9ce`、`539e8a53db3f858914cfe0d2132f11de34a691391ba71673a8b1e61367a963c7`、`53cd92f37ffd0822cc644717363ba239d75c6d9af0fa305339eaf34077edd22d`、`53efaac9244c24fab58216a907783748d48cb32dbdc2f1f6fb672bd49f12be4c`、`5c18c3e6f7ac0d0ac2b5fa9a6435ee90d6bd77995f85bed9e948097891d42ca2`、`5cda7d8294a8804d09108359dd2d96cdf4fdcf22ec9c00f0182d005afff76743`、`5f0db8216314da1f128b883b918e5ac722202a2ae0c4d0bf1c5da5914a66778e`、`6010d44cdca58cdec4559040e08798e7b28b9434bda940da0a670c93c84e33cd`、`60b65ebb921dca4762aef427181775d10bbffc30617d777102762ab7913a5aa1`、`6146aedfe47597606fb4b05458ec4b99d4e1042da7dc974fa33a57e282cd7349`、`6245b74b1cc830ed95cb630192c704da66600b90a331d9e6db70210acb6c7dfa`、`67cd191eb2322bf8b0f04a63a9e7cb7bc52fb4a4444fcb8fed2963884aede3aa`、`68f77119eae5e9d2404376f2d87e71e4ab554c026e362c57313e5881005ae79e`、`69e679daaaff3832c39671bf2b813b5530a70fb763d381f9a6e22e3bc493c8a9`、`6faa7deb1e1e0c3a7c62c2bb0ecdfa56b6e3ba4fe16971ec4572267ac70b9177`、`6fb397e90f72783adec279434fe805c732ddb7d1d6aa72f19e91a1bf585e1ea5`、`70db041fb5aadb63c1b8ae57ba2699baa0086e9b011219dcebcccbf632017992`、`7673f5468ba3cf01500f6bb6a19ce7208c8b6fc24f1a3a388eca491bc25cd9cd`、`77805a46f73e118ae2428f8c22ba28f79f7c60aeb6305d41c0bf3ebb9ce70f94`、`788265447391189ffc1956ebfec990dc051b56f506402d43cd1d4de96709c082`、`7be613237b57fbc3cb83d001efadeed9936a2f519c514ab80de8285bdc5a666c`、`7dbb7fab4782f5e3b0c416c05114f2a51f12643805d5f3d0cd80d32272f2731a`、`7ec77e643d8d7cc18cc67c123feceed91d10db1cc9fa0c49164cba35bb1da987`、`860f165c2240f2a83eb30c412755e5a025e25961ce4633683f5bc22f6a24ddb6`、`868ed69533fac80354a101410d3dd0a66f444385c6611cc85c5b0be49db2d6fd`、`89759e56d5c23085e47d2be2ce4ad4484dfdd4204044a78671ed434cec19b693`、`8b7fb1cd5c09f7ec57ccc0c4261c0b4df0604962556a1d401b9cbfd750df60ba`、`8d6e31c95d649c08cdc2f82085298173d03c03afe02f0dacb66dd3560149184f`、`942d763604d0aefdff10ce095f806195f351124a8433c96f5590d89d809a562f`、`98a5f30699564e6d9f74e737a611246262907b9e91b90348f7de53eb4cf32665`、`9e6011d6380207e2bf5105cde3d48e412db565b92cdc1b3c6aa15bd7bd4b099f`、`a106e0a6b7cc30b161e5ea0b1ec0f28ab89c2e1eb7ba2d5d409ddbabc3b037e6`、`a2b905c26e2b92e63de85d83e280249258cb21f300d8c4a3a6bdb488676e9bcf`、`a4a86e96f95f395fcf0ceb6a74a2564f4ba7adbe1b40cc702b054427327a0399`、`a8192656dd1db0be4cec9d03b4d10e0529d9c52c899eda8d8e72698acfb61419`、`a8f776bd3a9593e963b567ce790033fec2804ea0afb40a92d40e21d8f33d066f`、`b4966f8febdba6b2d674afffc65b1df11e7565acbd4517f1e5b9b36a8c6a16ed`、`bb25f1a73d095d57b2c8c9ac6780e4d412ddf3d9eef84a54903cc8e4eaefc335`、`bc82bce004afb6424e9d9f9fc04a84f58edf859c4029eda08f7309dbeec67696`、`c30198e0b0e470d4ac8821bd14bb754466e7974f1c20be8b300961e9e89ed1ea`、`caabc45e59820a4349db13f337063eddede8a0847ae313d89a800f241d8556c8`、`d3ef6643ad529d43a7ec313b52c8396dc52c4daad688360eb207ee91a1caf7b2`、`e3c818052237bb4bb061290ab5e2a55c3852c8a3fef16436b1197e8b17de2e18`、`e56ffcf5df2afd6b151c24ddfe7cd450f9208f59b5731991b926af0dce24285a`、`e8704bf6525c90e0f5664f400c3bf8ff5da565080a52126e0e6a62869157dfe3`、`e8a454cd8b57a243f0abeec6945c9b10616cfdcc4abfb4c618bfc469d026d537`、`eac776c3c83c9db1a770ffaf6df9e94611c8293cbd41cb9257148603b8f2be0b`、`ead0f3e6f0ca16b283f09526d09e8e8cba687dab642f0e102e5487cb565bf475`、`f011a136996fa53fdbde944da0908da446b9532307a35c44ed08241b5e602cc9`、`f2a2f4fa2ed5b2a94720a4661937da97ab21aa198a5f8c83bb6895aa2c398d22`、`f62f21ee7e642f272b881827b45ceb643c999a742e1d3eac13d1ba014d1e7f67`、`f9f0973dc74716b75291f5a9b2d59b08500882563011d1def2b8d0b1b9bbb8ae`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与定向投递（垃圾/鱼叉邮件分发伪装安装包与越南语公文诱饵）

* **行为序列与强迫交互**：
  1. **分支 A（macOS `OSX.OceanLotus` 投递线）**：APT32（OceanLotus）面向人权组织、媒体机构、科研院所及海事建设公司等 macOS 用户目标，借助恶意垃圾邮件（malspam emails）分发伪造的 `Adobe Flash Player` 安装器（具体形式为伪装成 Adobe Flash 更新的 macOS 应用程序捆绑包）或恶意 Word 文档。
  2. **分支 B（`KerrDown` Active MIME 文档投递线）**：攻击者向越南本土或使用越南语的私营企业、政府部门、活动人士及异见人士投递 Active MIME 格式的 Word 诱饵文档（如 SHA-256 为 `89e19df797481ae2d2c895bcf030fe19e581976d2aef90c89bd6b3408579bfc3` 的样本）。
  3. **分支 C（`KerrDown` 越南语 RAR 压缩包侧加载线）**：攻击者投放名为 `Don khieu nai.rar`（越南语，意为“投诉信”）等使用越南语命名的 RAR 压缩归档（SHA-256：`040abac56542a2e0f384adf37c8f95b2b6e6ce3a0ff969e3c1d572e6b4053ff3`），包内捆绑了一个正版旧版本 Microsoft Word 2007 可执行文件及同目录下的恶意组件 `wwlib.dll`。
* **真实诱骗原话 / 界面文案**：

> **【RAR 压缩包与内部可执行文件诱骗命名】**
> * `Don khieu nai.rar`（越南语原名，英文报告译为 "Complaint letter"，意为“投诉信”）
> * `Noi dung chi tiet don khieu nai gui cong ty.exe`（RAR 内伪装为公文的可执行程序名称，Unit 42 报告将其译注为 "Learn more about how to use your company"，直译为“发往公司的投诉信详细内容”）

#### 阶段 2：诱导打开载体（双击正版 Word 伪装文件或假 Flash 安装包）

* **行为序列与强迫交互**：
  1. **macOS `OSX.OceanLotus` 路径**：目标在本地打开伪装成 `Adobe Flash Player` 更新器的恶意应用程序捆绑包，或打开通过邮件收到的恶意 Word 文档，触发 `osx.oceanlotus` 后门载荷执行。
  2. **RAR 侧加载路径**：受害者解压 `Don khieu nai.rar` 后，看到看似普通投诉公文名的可执行文件 `Noi dung chi tiet don khieu nai gui cong ty.exe`（实为正版旧版 Microsoft Word 2007 程序副本）并双击运行；程序启动时依照 Windows DLL 搜索顺序自动侧加载同目录下的恶意 `wwlib.dll`（即 `KerrDown` 下载器）。
  3. **Active MIME Word 文档路径**：受害者打开如 `test.doc` 的 Active MIME 诱饵文档后，页面中央仅展示一张仿冒 Microsoft Word 2016 官方报错样式的蓝色图文提示，而页面下方两个独立表格单元格中已嵌入字号被缩小至 `1` 的两段 Base64 编码文本（分别对应 32 位与 64 位 PE DLL），借极小字号欺骗受害者忽略异常内容，同时规避自动检测工具对嵌入式二进制流的识别。
* **真实诱骗原话 / 界面文案**：原文未披露 macOS 假 Flash 安装器界面的具体逐字文本；Word 诱饵文档打开后的页面提示见阶段 3。

#### 阶段 3：端内强迫交互（以“Office 版本兼容错误”诱导点击 `Enable Content` 启用宏）

* **行为序列与强迫交互**：
  1. 在 Active MIME Word 诱饵文档中，Microsoft Word 顶部默认弹出黄色安全警告栏拦截宏运行，同时文档正文正中展示带有 `Microsoft Word 2016` 标识的蓝色提示图，谎称“检测到错误 30914-18”，宣称文档以不同于当前 Office 版本的格式保存，必须点击 `Enable Content` 开启兼容功能才能查看文档内容。
  2. 受害者为查看公文正文而点击顶部安全警告栏中的 `Enable Content` 按钮，立即放行文档内置的恶意 VBA 宏代码执行。
* **真实诱骗原话 / 界面文案**：

> **【Word 顶部安全警告栏与正文蓝色兼容错误提示图原文】**
> * `Security Warning   Macros have been disabled.   Enable Content`（安全警告：宏已被禁用。启用内容）
> * `"Microsoft Word 2016"`
> * `"Phát hiện lỗi 30914-18!"`（发现错误 30914-18！）
> * `"Tài liệu này đã được lưu trữ dưới phiên bản khác với phiên bản hiện tại của ứng dụng Microsoft Office. Để xem nội dung tài liệu, bạn cần phải kích hoạt tính năng tương thích với phiên bản hiện tại bằng cách nhấp vào nút “Enable Content”"`（此文档已以不同于当前 Microsoft Office 应用程序版本的格式存储。要查看文档内容，您需要点击“Enable Content”按钮以启用与当前版本的兼容功能。）

![阶段 3 实景（报告原图）：伪装为 Word 2016 兼容错误提示的越南语诱饵文档、Enable Content 按钮及下方字号 1 隐藏表格](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--4624a4318e_72815291.png)

#### 阶段 4：多阶段解密加载与无文件内存驻留远控（`KerrDown` → `Cobalt Strike Beacon`）

* **行为序列与强迫交互**：
  1. **Active MIME 宏路径**：宏代码检测受害主机系统架构（布尔变量 `iCheck` 为 `True` 表示 64 位，`False` 表示 32 位），从 `ActiveDocument.Tables(1)` 的第 `(1, 1)` 或 `(1, 2)` 单元格中读取字号为 `1` 的 Base64 字符串，剥离末尾 2 个字符后调用复用自 Motobit 的 `Base64Decode` 函数进行解码，将对应的 `KerrDown` PE DLL 落地保存为 `Users\Administrator\AppData\Roaming\main_background.png`。
  2. 落地的 `KerrDown` DLL 依据操作系统位数向远端发起伪装图片扩展名请求（32 位请求 `https://syn.servebbs[.]com/kuss32.gif`，64 位请求 `https://syn.servebbs[.]com/kuss64.gif`），下载加密载荷后使用 `DES` 算法解密，并直接在内存中执行 `Cobalt Strike Beacon`（最终载荷不落地写入磁盘），回连硬编码 C2 服务器 `https://b.cortanazone[.]com`。
  3. **RAR DLL 侧加载路径**：正版 Word 2007 执行体加载同目录 `wwlib.dll` 并调用导出函数 `FMain` → `wwlib.dll` 解码自身嵌藏的 Base64 Shellcode 并执行 → 第一阶段 Shellcode 使用开源压缩库 `UCL` 解压并执行第二阶段 Shellcode → 第二阶段 Shellcode 使用 `AES` 算法解密并执行第三阶段 Shellcode → 第三阶段 Shellcode 从远端地址 `https://cortanasyn[.]com/Avcv` 拉取第四阶段 Shellcode 并执行 → 第四阶段 Shellcode 将内嵌的 `Cobalt Strike Beacon` DLL 直接加载至内存执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：放大字号后可见左右单元格中的 32 位与 64 位 Base64 编码 PE DLL 文本及解码后的 MZ 头](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--4624a4318e_66d26ebf.png)

![阶段 4 实景（报告原图）：恶意宏根据系统位数变量 iCheck 选取对应表格单元并调用 Base64Decode 的代码片段](../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--4624a4318e_90dc695b.png)

---

### 真实样本静态逆向与代码对抗特征

1. **Active MIME Word 诱饵宏的架构判断与表格 Base64 解码逻辑（Unit 42 Figure 3）**：
   宏代码将 64 位与 32 位 `KerrDown` PE DLL 分别以极小字号（font size = 1）隐藏在文档第一张表的左/右单元格中，通过布尔值 `iCheck` 按系统位数提取并剥离末尾 2 字符后调用复用自 Motobit 的 VBS `Base64Decode` 函数还原二进制（解码开头均为 `TVqQ...` 即 `MZ` 头）：
   ```vb
   Dim b As String
   Dim a As String
   Dim tableNew As Table
   Set tableNew = ActiveDocument.Tables(1)
   If (iCheck = True) Then
       a = tableNew.Cell(1, 1).Range.Text
       a = Left(a, Len(a) - 2)
       b = Base64Decode(a)
   Else
       a = tableNew.Cell(1, 2).Range.Text
       a = Left(a, Len(a) - 2)
       b = Base64Decode(a)
   End If
   ```
2. **`KerrDown` 侧加载变体的五级多态壳代码加载链**：
   * 正版 Microsoft Word 2007 可执行文件加载同目录 `wwlib.dll` 并执行导出函数 `FMain`；
   * `wwlib.dll` 内置 Base64 编码的第一阶段 Shellcode → `UCL` 压缩的第二阶段 Shellcode → `AES` 加密的第三阶段 Shellcode → 远端下载 `https://cortanasyn[.]com/Avcv` 的第四阶段 Shellcode → 内存加载内嵌 `Cobalt Strike Beacon` DLL。
3. **`OSX.OceanLotus`（`osx.oceanlotus`）Malpedia 字节码与 XOR 解码特征（YARA 规则）**：
   AlienVault Labs 与 Malpedia 归档的 `osx.oceanlotus` 静态检测特征包含 XOR 解码循环与硬编码常量字节序列：
   ```yara
   rule osx_oceanlotus_w0 {
       meta:
           author = "AlienVault Labs"
           description = "OceanLotus XOR decode function"
       strings:
           $xor_decode = { 89 D2 41 8A ?? ?? [0-1] 32 0? 88 ?? FF C2 [0-1] 39 ?A [0-1] 0F 43 D? 4? FF C? 48 FF C? [0-1] FF C? 75 E3 }
       condition:
           $xor_decode
   }

   rule osx_oceanlotus_w1 {
       meta:
           author = "AlienVault Labs"
           description = "OceanLotus constants"
       strings:
           $c1 = { 3A 52 16 25 11 19 07 14 3D 08 0F }
           $c2 = { 0F 08 3D 14 07 19 11 25 16 52 3A }
       condition:
           any of them
   }
   ```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Tracking OceanLotus' Custom Downloader KerrDown and Decoy Lures](https://unit42.paloaltonetworks.com/tracking-oceanlotus-new-downloader-kerrdown)
  * [OSX.OceanLotus Malware Family Technical Dossier](https://malpedia.caad.fkie.fraunhofer.de/details/osx.oceanlotus)
