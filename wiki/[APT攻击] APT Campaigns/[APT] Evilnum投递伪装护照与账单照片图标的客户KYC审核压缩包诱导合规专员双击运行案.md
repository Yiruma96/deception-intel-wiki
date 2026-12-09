# [APT] Evilnum投递伪装护照与账单照片图标的客户KYC审核压缩包诱导合规专员双击运行案

* **攻击类型**：鱼叉式网络钓鱼 / 云盘加密或打包恶意归档投递 / 双扩展名 LNK 图标伪装与真实客户证件弹窗掩护
* **活跃时间与地区**：至少自 2018 年 5 月（JS 组件首次曝光）及 2018 年 12 月（C# 组件 v2.5 现身）起持续至 2020 年 7 月（C# v4.0 于 2020 年 4 月出现） · 主要面向欧盟国家与英国，亦波及澳大利亚与加拿大等设有分支办公区的在线交易及金融科技（Fintech）企业
* **涉事软件与样本**：
  * **伪装载体**：托管于 Google Drive 的 ZIP 压缩包，内含多个采用双扩展名并伪装成信用卡、身份证件与地址证明账单照片的 `.LNK` 快捷方式；真实客户证件照片诱饵
  * **自研恶意组件**：`Evilnum JS`（v1.3–v2.1+）；`Evilnum C#`（内部代号 `Marvel`；v2.5、v2.7.1、v3、v4.0；v4.0 封装于 MSI 安装包，释放至 `%LOCALAPPDATA%\Microsoft\Mediia`，主载荷伪装为 `System.Memmory.dll`，截屏暂存 `SC4.P7D`）
  * **采购自 Golden Chickens MaaS 的 OCX/ActiveX 套件（共用 `TerraLoader` 加载器）**：`More_eggs`（v6.5、v6.6、v6.6b）、`TerraPreter`（内存加载 Meterpreter `metsrv.dll`）、`TerraStealer`（又名 `SONE` / `Stealer One`）、`TerraTV`（释放至 `C:\Users\Public\Public Documents\57494E2D3850535046373333503532\`，通过未签名 `ACTIVEDS.dll` 劫持合法 TeamViewer 并在 `%APPDATA%\log_CZ72kGqTdU.txt` 记录凭据）
  * **被滥用系统/开源工具与 C2 基础设施**：系统工具 `cmstp.exe`、`regsvr32.exe`、`msxsl.exe`、`cmd.exe`；开源/第三方工具 `LaZagne`、`Bypass-UAC`、`IronPython`、`ChromeCookiesView`、`Mail PassView`、`ProduKey`、`plink`、`stunnel`、`PythonProxy`、`pysoxy`（代理节点 `185.62.189[.]210`）；死信箱页面托管于 GitHub、GitLab 与 Reddit；自研组件 C2 主要使用乌克兰 FreeHost 与荷兰 Dotsi 的纯 IP 服务器；Golden Chickens C2 含 `cdn.lvsys[.]com`（跳转 `d2nz6secq3489l.cloudfront[.]net`）与 `faxing-mon[.]best`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：定向投递含云盘 KYC 资料链接的鱼叉邮件

* **行为序列与强迫交互**：
  1. Evilnum 专门锁定提供在线交易平台与金融工具的金融科技公司，优先针对日常高频接收客户实名审核材料的技术支持代表（technical support representatives）与客户经理（account managers）。
  2. 攻击者发送鱼叉式钓鱼邮件，邮件内附带指向 Google Drive 云盘托管的 ZIP 压缩包下载链接，利用金融行业常规客户开户身份核验（Know Your Customer, KYC）业务流程降低收件人警惕。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 针对目标企业的鱼叉邮件中包含托管在 Google Drive 上的 ZIP 文件下载链接，诱导接收客户材料的客服及合规人员下载查看（`"Targets are approached with spearphishing emails that contain a link to a ZIP file hosted on Google Drive."`）。原文未披露具体邮件正文的逐字引文。

#### 阶段 2：解压呈现双扩展名 KYC 证件照片快捷方式

* **行为序列与强迫交互**：
  1. 合规或客服人员将云盘 ZIP 压缩包下载至办公终端并解压后，文件夹内展示多个采用“双扩展名”命名的 `.LNK` 快捷方式文件。
  2. 借助 Windows 资源管理器默认隐藏已知文件扩展名的机制，这些快捷方式在界面上仅显示为常见的图片/文档名与对应图标，伪装成客户提交的信用卡照片、身份证/护照照片或用于证明居住地址的账单照片。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 压缩包内包含多个采用双扩展名伪装的快捷方式文件，在外观上诱使受害者误认为它们是正常的 KYC 客户核验文件或图片（主要为信用卡照片、身份证件或地址证明账单），原文指出：`"These shortcut files have 'double extensions' to try to trick the user into opening them, thinking they are benign documents or pictures"`。

#### 阶段 3：双击核验引发后台脚本落地与真实证件弹窗掩护

* **行为序列与强迫交互**：
  1. 受害员工双击任意一个伪装照片图标时，Windows 执行该 `.LNK` 快捷方式：快捷方式首先扫描自身文件内容中带有特定标记的行，提取并写入本地 `.js` 恶意脚本后立即执行。
  2. 为防止员工因打不开图片而产生怀疑并上报安全部门，恶意 JS 脚本会立即释放并打开一张与快捷方式同名的**真实图片文件**（配备正确图片扩展名），同时自动删除原 `.LNK` 快捷方式。
  3. 前台弹出的照片是攻击者在多年行动中从往期受害金融机构真实窃取的客户身份证、信用卡或账单（仅在跨区域投递时更换对应地区证件），极具迷惑性，使审核专员误以为已完成正常开户资料查看。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段施害方额外界面提示文案（前台呈现的为从过往受害者处窃取的真实客户身份证件/账单照片）。

#### 阶段 4：多组件冗余驻留与交易/客户数据窃密

* **行为序列与强迫交互**：
  1. **一阶段 JS 驻留与信息回传**：JS 组件通过注册表 `Run` 键持久化，解析专门创建的 GitHub、GitLab 或 Reddit 页面提取 C2 IP 地址，获取终端安全软件清单并支持上传/下载文件及执行命令。
  2. **二阶段 MSI 与 C# 后门部署**：攻击者人工下发指令通过 MSI 安装包部署 C# 组件（v4.0，即 `Marvel`），将文件释放至 `%LOCALAPPDATA%\Microsoft\Mediia` 并转移隐藏，同时清理 `%LOCALAPPDATA%\Temp` 下的 `.lnk` 残留；C# 组件根据鼠标移动周期截取桌面画面保存为 `SC4.P7D`，并支持盗取 Chrome Cookie 与已保存密码。
  3. **Golden Chickens 与 Python 套件收割**：针对高价值目标，操作员借助批处理调用 `cmstp.exe` 与远程脚本部署 `More_eggs`、`TerraPreter`、`TerraStealer` 与 `TerraTV`（隐藏界面的静默 TeamViewer 远控），并搭配 `LaZagne`、`IronPython`（按键记录、截屏、DirectSound 录音）及 SSL 反向代理，系统窃取客户名单与投资交易表格、内部演示文稿、交易平台软件许可与凭据、邮箱凭据、VPN 配置以及新的客户银行卡和 KYC 身份证明文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（C# 组件 C2 校验返回内部标记字符串 `"youwillnotfindthisanywhare"`）。

---

### 真实样本静态逆向与代码对抗特征

* **多层组件独立冗余与痕迹清理**：自研 JS 组件（纯 IP C2）、C# 组件（MSI 安装 + 独立 IP/GitLab C2）与外采 Golden Chickens 套件（域名 C2）各自独立运行；C# 组件负责清理初始阶段 `.lnk` 残留文件并执行截屏，由 JS 组件跨组件搜寻并回传截屏文件，避免单一组件被查杀导致失联。
* **社交媒体死信箱与服务器身份校验**：JS 组件解析 GitHub、GitLab 或 Reddit 帖子动态提取 C2 地址；C# v4.0 先向硬编码 IP 请求 `/Validate/valsrv` 并核对响应正文中的 `"youwillnotfindthisanywhare"` 字样，未通过校验则回退解析 GitLab 页面。
* **系统库名称仿冒与固定 AES 混淆**：C# v4.0 安装后先由文件复制器将组件从 `%LOCALAPPDATA%\Microsoft\Mediia` 移至其他目录，主体 DLL 命名为 `System.Memmory.dll` 仿冒 .NET 系统库，全版本沿用相同密钥与 IV 对内置字符串及载荷进行 AES 加密。
* **MaaS 加载器反分析与合法进程劫持**：
  * `TerraLoader` 执行参数、文件名、扩展名、硬件断点及进程加载模块完整性校验；
  * `More_eggs` 依据受害机主机名与处理器家族信息拼接动态解密密钥，且初始 JS 绑定 `msxsl.exe` 绝对路径以阻断异机/异账户分析；
  * `TerraPreter` 插入大量无操作 Dummy API 与递增后缀的 RC4 密钥暴力试探耗时对抗沙箱模拟器，并通过 `GrayStringW` 回调函数在内存中解密加载 Meterpreter `metsrv.dll`；
  * `TerraTV` 将签名版 TeamViewer 释放至公共目录，利用未签名同名 `ACTIVEDS.dll` 实施搜索顺序劫持并挂钩 `DefWindowProcW` 消息处理，静默隐藏托盘图标与主窗口并将 TeamViewer ID 和密码写入本地日志供图形化接管。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [More evil: A deep look at Evilnum and its toolset - ESET WeLiveSecurity](https://www.welivesecurity.com/2020/07/09/more-evil-deep-look-evilnum-toolset)
