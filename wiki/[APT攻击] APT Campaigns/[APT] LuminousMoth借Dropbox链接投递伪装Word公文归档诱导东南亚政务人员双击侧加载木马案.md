# [APT] LuminousMoth 借 Dropbox 伪装 Word 公文链接与 USB 隐藏文件诱骗攻击东南亚政务人员案

* **攻击类型**：APT 鱼叉式网络钓鱼 / DLL 侧加载与可移动存储蠕虫传播（Dropbox `file_subpath` 伪装 DOCX 归档 + 合法签名程序侧加载恶意 DLL + USB 文件隐藏诱骗双击 `USB Driver.exe` + 伪装签名版 Zoom 窃密器与 Chrome Gmail Cookie 会话劫持）
* **活跃时间与地区**：至少自 2020 年 10 月起持续至 2021 年 7 月（核心载荷编译于 2020 年 12 月至 2021 年 3 月；Kaspersky Securelist 于 2021-07 公开披露）；**东南亚地区**——早期集中于**缅甸**（约 100 名受害者），随后大规模转向**菲律宾**（近 1,400 名受害者，已知目标数量达缅甸的 10 倍以上），重点覆盖国内外政府实体
* **涉事软件与样本**：
  * **鱼叉链接与诱饵归档**：利用 Dropbox `file_subpath` 参数伪装成 `.DOCX` 的 RAR 归档 `COVID-19 Case 12-11-2020.rar`，以及冒充缅甸政府机构的归档 `COVID-19 Case 12-11-2020(MOTC).rar`（缅甸交通和通信部 MOTC）与 `DACU Projects.r01`（缅甸对外经济关系部 FERD 下属发展援助协调处 DACU）
  * **核心侧加载组合与持久化**：合法程序 `igfxem.exe`（原 Microsoft Silverlight `sllauncher.exe`，USB 传播时重命名为 `USB Driver.exe`）侧加载恶意 `version.dll`；合法 `winword.exe` 侧加载恶意 `wwlib.dll`；早期变种采用 `winword.exe` 侧加载 `wwlib.dll` 搭配 `PrvDisk.exe` 侧加载 `DkAr.dll`；启动项注册表键值 `"Opera Browser Assistant"`；驻留路径 `C:\Users\Public\Documents\Shared Virtual Machines\`；事件同步互斥体 `nfvlqfnlqwnlf`、`qjlfqwle21ljl`、`fjsakljflwqlqewq`
  * **后渗透工具**：伪装版 Zoom 窃密程序 `ZoomVideoApp.exe`（携带北京北大方正集团上海子公司 **Founder Technology** 有效数字签名，配合配置文件 `zVideoUpdate.ini` 与路径日志 `VideoCoingLog.txt`）、Chrome Cookie 窃密工具（解密本地 Chrome `Cookies` 与 `Local State` 劫持 Gmail 会话）
  * **C2 与仿冒域名/IP**：C2 IP `103.15.28[.]195`、`202.59.10[.]253`、`45.204.9[.]70`；C2 域名 `updatecatalogs[.]com`；仿冒缅甸媒体与政府域名 `mmtimes[.]net`、`mmtimes[.]org`、`7daydai1y[.]com`、`irrawddy[.]com`、`mopfi-ferd[.]com`（另有疑似仿冒 Zoom API 域名关联同一 IP）
  * **关联 HoneyMyte 组件**：`FmtOptions.exe` / `FmtOptions.dll` / `work.dat` / `yerodns.dll` 与 `mcf.exe` / `mcutil.dll` / `mfc.ep`（PlugX）
  * **完整样本哈希清单（MD5 / SHA-1 / SHA-256）**：
    * `version.dll`（2020-12-24 至 2021-01-14 编译）：
      * `0f8b7a64336b4315cc0a2e6171ab027e` / `2d0296ac56db3298163bf3f6b622fdc319a9be23` / `59b8167afba63b9b4fa4369e6664f274c4e2760a4e2ae4ee12d43c07c9655e0f`
      * `37054e2e8699b0bdb0e19be8988093cd` / `5e45e6e113a52ba420a35c15fbaa7856acc03ab4` / `a934ae0274dc1fc9763f7aa51c3a2ce1a52270a47dcdd80bd5b9afbc3a23c82b`
      * `c05cdf3a29d6fbe4e3e8621ae3173f08` / `75cd21217264c3163c800e3e59af3d7db14d76f8` / `869e7da2357c673dab14e9a64fb69691002af5b39368e6d1a3d7fda242797622`
      * `5ba1384b4edfe7a93d6f1166da05ff6f` / `6d18970811821125fd402cfa90210044424e223a` / `857c676102ea5dda05899d4e386340f6e7517be2d2623437582acbe0d46b19d2`
      * `afb777236f1e089c9e1d33fce46a704c` / `cf3582a6cdac3e254c017c8ce36240130d67834a` / `1ec88831b67e3f0d41057ba38ccca707cb508fe63d39116a02b7080384ed0303`
    * `wwlib.dll`（2020-12-24 编译）：`4fbc4835746a9c64f8d697659bfe8554` / `b43d7317d3144c760d82c4c7506eba1143821ac1` / `95bcc8c3d9d23289b4ff284cb685b741fe92949be35c69c1faa3a3846f1ab947`
    * 关联载荷（`FmtOptions.dll`、`yerodns.dll`、`mcutil.dll`）：
      * `b31008f6490ffe7ba7a8edb9e9a8c137` / `c1945fd976836ba2f3fbeafa276f60c3f0e9a51c` / `4a4b976991112b47b6a3d6ce19cc1c4f89984635ed16aea9f88275805b005461`（`FmtOptions.dll`）
      * `ac29cb9c702d9359ade1b8a5571dce7d` / `577ad54e965f7a21ba63ca4a361a3de86f02e925` / `d8de88e518460ee7ffdffaa4599ccc415e105fc318b36bc8fe998300ee5ad984`（`yerodns.dll`）
      * `afe30b5dd18a114a9372b5133768151c` / `9a6f97300017a09eb4ea70317c65a18ea9ac49bd` / `cf757b243133feab2714bc0da534ba21cbcdde485fbda3d39fb20db3a6aa6dee`（`mcutil.dll`）
      * `95991f445d846455b58d203dac530b0b` / `cee6afa1c0c8183900b76c785d2989bd1a904ffb` / `f27715b932fb83d44357dc7793470b28f6802c2dc47076e1bc539553a8bfa8e0`（`mcutil.dll`）
    * 后渗透工具 `ZoomVideoApp.exe`（2021-03-02 编译）：`c727a8fc56cedc69f0cfd2f2f5796797` / `75d38bf8b0053d52bd5068adf078545ccdac563f` / `361ccc35f7ff405eb904910de126a5775de831b4229a4fdebfbacdd941ad3c56`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：鱼叉邮件投递与 Dropbox `file_subpath` 伪装 Word 文档链接

* **行为序列与强迫交互**：
  1. 攻击者向缅甸、菲律宾等东南亚国家的政府部门及高价值目标发送鱼叉钓鱼邮件，邮件内附带一个指向 Dropbox 的网盘下载链接。
  2. 攻击者利用 Dropbox 下载链接的 `file_subpath` 参数，将压缩包路径在 URL 末尾伪装成 `.DOCX` 结尾的 Word 文档名称（如 `COVID-19 Case 12-11-2020(2).docx`），使受害者误以为点击后下载或预览的是疫情通报或政府合作 Word 公文。
  3. 类似归档文件直接冠以缅甸政府实体名称，如 `COVID-19 Case 12-11-2020(MOTC).rar`（缅甸交通和通信部）及 `DACU Projects.r01`（缅甸对外经济关系部发展援助协调处），以进一步降低政务人员警惕。
* **真实诱骗原话 / 界面文案**：

> **【鱼叉链接与政务公文伪装文件名原文】**
> * `hxxps://www.dropbox[.]com/s/esh1ywo9irbexvd/COVID-19%20Case%2012-11-2020.rar?dl=0&file_subpath=%2FCOVID-19+Case+12-11-2020%2FCOVID-19+Case+12-11-2020(2).docx`
> * `"COVID-19 Case 12-11-2020(MOTC).rar"`（COVID-19 病例 12-11-2020（交通和通信部）.rar）
> * `"DACU Projects.r01"`（发展援助协调处项目.r01）
>
> **【原文转述话术】**
> * 攻击者向目标发送包含 Dropbox 下载链接的鱼叉邮件，链接通过设置 `file_subpath` 参数指向 `.DOCX` 扩展名，将实际的 RAR 归档包伪装成政府疫情通报或政务合作 Word 公文。

#### 阶段 2：解压归档并触发双组白加黑 DLL 侧加载与 Cobalt Strike 下载

* **行为序列与强迫交互**：
  1. 受害者点击 Dropbox 链接下载并解压 RAR 归档，内部包含两对“合法签名可执行文件 + 同名恶意 DLL”：`igfxem.exe`（原为 Microsoft Silverlight `sllauncher.exe`）与 `version.dll`，以及合法 `winword.exe` 与 `wwlib.dll`。
  2. 触发执行后，`igfxem.exe` 侧加载同目录下的 `version.dll` 并传入 `assist` 参数：`version.dll` 创建互斥事件 `nfvlqfnlqwnlf` 防止重复运行，并立即启动 `winword.exe` 以侧加载下一阶段载荷 `wwlib.dll`。
  3. `version.dll` 随后在系统注册表 Run 键下写入 `"Opera Browser Assistant"` 启动项实现重启持久化（以 `assist` 参数开机自启）。
  4. 与此同时，被 `winword.exe` 侧加载的 `wwlib.dll` 向 C2 服务器 `103.15.28[.]195`（或 `updatecatalogs[.]com`）发起 HTTP GET 请求，下载使用 Gmail 可塑流量配置文件（malleable profile）伪装正常通信的 Cobalt Strike Beacon 载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：LuminousMoth 初始感染链示意图——RAR 归档释放 igfxem.exe/version.dll 与 winword.exe/wwlib.dll 双侧加载组合，分别负责 U 盘蠕虫扩散与连接 updatecatalogs.com 拉取载荷](../assets/report_screenshots/p5_apt/securelist-com-66f3d5ab02_a816152d.png)

#### 阶段 3：U 盘文件隐藏劫持与诱骗双击横向传播

* **行为序列与强迫交互**：
  1. 在 `assist` 分支下，`version.dll` 检测当前是否接入可移动磁盘；若发现 U 盘等可移动设备，即枚举盘内文件列表写入 `udisk.log`，并以 `system` 参数再次拉起自身（创建事件 `qjlfqwle21ljl`）。
  2. 在 `system` 分支下，恶意代码在已接入的 U 盘上创建带非 ASCII 字符的隐藏目录，将受害者原有全部文件以及上述 4 个恶意组件（2 个合法 EXE 与 2 个恶意 DLL）全部移入该隐藏目录。
  3. 随后恶意代码将 `igfxem.exe` 重命名为 `USB Driver.exe` 并与 `version.dll` 一同置于 U 盘根目录；受害者插入 U 盘后发现原有文件全部“消失”，根目录下仅剩一个 `USB Driver.exe`，被迫双击运行该程序以找回文件。
  4. 在 U 盘上下文无参数双击 `USB Driver.exe` 将触发第 3 执行分支：先把隐藏目录中的 4 个组件复制到新主机的 `C:\Users\Public\Documents\Shared Virtual Machines\`，再以 `assist` 参数启动 `igfxem.exe` 感染新主机，同时调用 `explorer.exe` 弹出隐藏目录向受害者展示原有文件，使其毫无察觉已完成跨机传播。
  5. *(早期传播变种补充)*：在 `version.dll` 启用前的更早版本中，`wwlib.dll` 直接承担 U 盘扩散职责（以 `Assistant` 参数或无参区分执行，创建事件 `fjsakljflwqlqewq` 并启动 `PrvDisk.exe` 侧加载 `DkAr.dll` 下载 Beacon）。该变种仅扫描 U 盘上的 `.DOC` / `.DOCX` 文件，将原文档移入隐藏目录（并将 4 个组件藏于 `[盘符]:\System Volume Information\en-AU\Qantas`），再把自带 Word 图标的 `winword.exe` 复制为 `<原文档名>.exe` 放回原位，诱骗受害者以为打开的是原本的 Word 文档而双击触发感染。
* **真实诱骗原话 / 界面文案**：

> **【U 盘根目录伪装诱饵文件名】**
> * `"USB Driver.exe"`（伪装为 U 盘驱动程序，在受害者原文件被全部移入非 ASCII 隐藏目录后单独留置于根目录诱使点击）
> * 早期变种：`"<原文档名>.doc.exe"` / `"<原文档名>.docx.exe"`（沿用 `winword.exe` 官方 Word 图标替换原 Word 文档诱骗双击）

#### 阶段 4：伪装签名版 Zoom 窃密器外传文档与 Chrome Gmail 会话劫持

* **行为序列与强迫交互**：
  1. 针对缅甸部分高价值失陷主机，攻击者进一步投递伪装成视频会议软件 Zoom 的定向窃密木马 `ZoomVideoApp.exe`；该二进制携带北京北大方正集团上海子公司 **Founder Technology** 持有的有效数字证书签名，以逃避终端安全产品拦截。
  2. `ZoomVideoApp.exe` 读取同目录下的配置文件 `zVideoUpdate.ini`，按配置扫描三个指定目录及本地/可移动磁盘根目录中匹配 `zKBCrypto` 扩展名列表的文档，复制至暂存目录 `<zWebService>\%Y-%m-%d %H-%M-%S<zCrashReport>`，并将原路径清单写入 `VideoCoingLog.txt`、将文件哈希清单写入 `zzhost` 指定路径。
  3. 随后调用预设路径（`XmppDll`）的本地压缩工具将暂存目录打包为 `.rar` 归档，并通过静态链接的 CURL 库自动上传至 `zAutoUpdate` 指定的 C2 服务器。
  4. 针对部分失陷主机，攻击者还部署了 Chrome Cookie 窃密工具（需传入本地用户名参数）：读取 `Local State` 中的 Base64 编码 `encrypted_key` 并配合 `CryptUnprotectData` API 解密 `Cookies` 数据库，精准提取 `SID`、`OSID`、`HSID`、`SSID`、`LSID`、`APISID`、`SAPISID`、`ACCOUNT_CHOOSER` 8 个核心认证 Cookie 输出至终端，经 Kaspersky 实测可直接用于无密接管并冒充受害者的 Gmail 邮箱会话。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **`version.dll` 三分支路由机制**：
  * `assist` 参数：创建互斥事件 `nfvlqfnlqwnlf` → 启动 `winword.exe` 侧加载 `wwlib.dll` → 写入 `Opera Browser Assistant` 注册表启动项 → 检测可移动磁盘生成 `udisk.log` → 以 `system` 参数重启自身。
  * `system` 参数：创建互斥事件 `qjlfqwle21ljl` → 将 U 盘原文件与 4 个载荷组件移入非 ASCII 隐藏目录 → 根目录释放 `USB Driver.exe` + `version.dll`。
  * 无参数（受害者从 U 盘双击 `USB Driver.exe`）：复制 4 个组件至 `C:\Users\Public\Documents\Shared Virtual Machines\` → 启动 `igfxem.exe assist` 持久化驻留 → 调用 `explorer.exe` 展示原文件掩人耳目。
* **伪装 Zoom 窃密器配置文件（`zVideoUpdate.ini` 参数结构）**：
  * 除 `Version`（AES IV）、`ArgName`（AES Key）与 `zCrashReport`（暂存目录后缀）外，其余参数均经 Base64 编码（代码中预留了 AES 解密逻辑但实际未启用）：`zAutoUpdate`（C2 上传 URL）、`XmppDll`（外部 RAR 压缩工具路径）、`zKBCrypto`（分号分隔的目标文件扩展名）、`zWebService`（暂存目录前缀）、`zzhost`（文件哈希清单输出路径）、`zDocConverter`/`zTscoder`/`zOutLookIMutil`（3 个指定扫描目录路径）。
* **Chrome Cookie 窃密靶向路径与提取字段**：
  * 目标文件：`C:\Users\[USERNAME]\AppData\Local\Google\Chrome\User Data\Default\Cookies` 与 `C:\Users\[USERNAME]\AppData\Local\Google\Chrome\User Data\Local State`。
  * 提取字段：`SID`、`OSID`、`HSID`、`SSID`、`LSID`、`APISID`、`SAPISID`、`ACCOUNT_CHOOSER`（调用 Windows `CryptUnprotectData` 解密）。
* **与 HoneyMyte（Mustang Panda）的设施与 TTP 重合**：`updatecatalogs[.]com` 解析 IP 与 HoneyMyte 2020 年初期行动中仿冒缅甸媒体域名 `webmail.mmtimes[.]net` 一致，且部分先被 HoneyMyte 感染的主机后续又感染了 LuminousMoth；两者共用 DLL 侧加载、Cobalt Strike 加载器、Chrome Cookie 窃密器及水坑/仿冒域名基础设施。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [LuminousMoth APT: Sweeping attacks for the chosen few - Kaspersky Securelist](https://securelist.com/apt-luminousmoth/103332)
