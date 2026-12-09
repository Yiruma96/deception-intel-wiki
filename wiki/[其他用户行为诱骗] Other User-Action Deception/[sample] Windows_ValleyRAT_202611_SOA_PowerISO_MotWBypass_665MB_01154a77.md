# [sample] 银狐 ValleyRAT 2026-11 对账单镜像 SOA.iso（PowerISO 光盘镜像隐藏 DLL 侧载实样 · 01154a77）

* **攻击类型**：其他用户行为诱骗（光盘镜像容器投递、MotW 标记绕过与签名白程序 DLL 侧载 / Container Evasion & DLL Sideloading）
* **活跃时间与地区**：2026-11-25 首次捕获（MalwareBazaar 归档；内嵌可执行文件数字签名时间戳为 `2026-10-13T07:37:14Z`） · 面向外贸结算与财务人员 Windows 终端；公开样本档案未披露具体受害地区、感染量与涉案金额
* **涉事软件与样本**：
  * **外层镜像载体**：`SOA.iso`（标准 ISO-9660 `CD001` 光盘镜像，实测 `6,813,696` 字节，由 `PowerISO` 构建，卷标 `7015`）
  * **恶意家族归属**：`ValleyRAT (SilverFox)`（依据原档案与 MalwareBazaar 情报归属；注：镜像内静态可见签名证书链与 WinHTTP API，未包含明文 C2 域名）
  * **镜像内可见启动程序**：`20261125_FC50233DE520A567015.EXE`（`1,242,672` 字节，SHA-256 `52c199ff709dff5bb42f7a9a39f5b5d5782f2e10772b18d839fbf90bc41a7d05`；版本信息 `CompanyName=Tencent`、`FileDescription=腾讯移动应用引擎SDK`、`ProductName=Androws`、`FileVersion=1.1001.86.0`；携带有效 `DigiCert Trusted G4 Code Signing RSA4096 SHA384 2021 CA1` 签名，主体 `Tencent Technology (Shenzhen) Company Limited`，有效期 `2026-04-08` 至 `2027-04-07`）
  * **镜像内隐藏恶意/依赖组件（ISO 文件标志 `Hidden=1`）**：`PCYYB_SDK_DLL.DLL`（`4,063,016` 字节，SHA-256 `70a7e4c241fa40101a6cbf52dd448ce9a40e36c1479f5d2744577abaf025b80a`，版本信息 `CompanyName=.T.`、`FileDescription=Setup`、`FileVersion=2.6.9.1`），连同 `MSVCP140*.DLL`、`VCCORLIB140.DLL`、`VCRUNTIME140*.DLL` 等 9 个 VC++ 运行库均为隐藏属性
  * **内置关键 API 特征**：`WinHttpOpen`、`WinHttpConnect`、`WinHttpSendRequest`、`WinHttpReadData`、`autoOpenOnInstallComplete`
  * **SHA-256**：`01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_01154a7727e5_01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_01154a7727e5ca63.iso`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以财务对账单（SOA）名义投递 ISO 光盘镜像

* **行为序列与强迫交互**：
  1. 依据原档案记录，攻击者面向财务及外贸结算人员投递名为 `SOA.iso`（Statement of Account，对账单）的 6.81 MB（约 6.50 MiB）PowerISO 打包镜像文件。
  2. 借助浏览器/邮件下载的 `.iso` 容器在 Windows 双击挂载为虚拟光驱时，内部文件可剥离 Mark-of-the-Web（MotW）安全隔离标记，从而削弱 SmartScreen 对内嵌可执行体的拦截力度。
* **真实诱骗原话 / 界面文案**：原文未披露投递邮件正文对话（文件层面以财务术语 `"SOA.iso"` 作为对账单诱饵）。

#### 阶段 2：诱导挂载镜像并隐藏配套 DLL 仅暴露单一执行入口

* **行为序列与强迫交互**：
  1. 受害者双击 `SOA.iso` 后，Windows 自动将其挂载为只读虚拟光驱盘符。
  2. 镜像根目录将 `PCYYB_SDK_DLL.DLL` 及全部 9 个 VC++ 运行库均设置了 ISO-9660 目录隐藏位（`flags=1`），在默认未开启“显示隐藏文件”的资源管理器视图中，用户仅能看到带有有效数字签名的 `20261125_FC50233DE520A567015.EXE`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段弹窗或界面提示文案。

#### 阶段 3：通过合法签名的腾讯白程序侧载同目录 `PCYYB_SDK_DLL.DLL`

* **行为序列与强迫交互**：
  1. 用户双击运行 `20261125_FC50233DE520A567015.EXE`（原版签名的“腾讯移动应用引擎SDK / Androws”组件）后，进程依据同目录优先搜索顺序自动侧载隐藏的 `PCYYB_SDK_DLL.DLL`。
  2. 静态分析边界说明：镜像内置程序与 DLL 包含全套 `WinHttp*` 联网 API 与微软/DigiCert 证书验证链，但无明文 C2 域名或 IP 字符串，具体通信地址需在隔离沙箱动态执行或对 `PCYYB_SDK_DLL.DLL` 进一步反汇编还原。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：`ValleyRAT` 远控驻留与终端对抗

* **行为序列与强迫交互**：
  1. 依据原档案与 MalwareBazaar 情报归属，侧载激活后的 `ValleyRAT` 载荷进一步在受害主机建立持久化通道、检测并尝试对抗终端防护软件，并实施远程控制与财务凭证窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **ISO-9660 隐藏属性与白加黑侧载布局（提取自本地实样 `01154a77...iso`，6,813,696 字节）**：
  * **容器与隐藏机制**：镜像偏移 `0x8000` 主卷描述符明确包含 `CD001` 与 `PowerISO` 构建标识；根目录 11 个文件中，10 个 DLL 全部启用隐藏标志位，仅暴露唯一白签名 EXE 诱导双击。
  * **正规品牌签名借用**：宿主程序 `20261125_FC50233DE520A567015.EXE` 持有效腾讯数字签名（`Tencent Technology (Shenzhen) Company Limited`），利用合法大厂签名信誉掩护同目录下伪装为 `Setup`（`CompanyName=.T.`）的 4.06 MB 恶意 `PCYYB_SDK_DLL.DLL`。
* **非功能性结构摘要与防御缓解**：

```text
Container       : ISO-9660 (CD001) | 6,813,696 bytes | AppID="PowerISO" | VolID="7015"
Visible Entry   : 20261125_FC50233DE520A567015.EXE (1,242,672 B, Tencent signed, "腾讯移动应用引擎SDK")
Hidden Entries  : PCYYB_SDK_DLL.DLL (4,063,016 B, flags=1 Hidden, Company=".T.") + 9 VC++ runtime DLLs
Network Prim.   : Embedded WinHTTP APIs (WinHttpOpen / WinHttpConnect / WinHttpSendRequest); no plaintext C2
```

  * **防御缓解**：邮件与端侧门控应对外部来源的 `.iso` 光盘镜像实施递归拆包扫描，重点核查带隐藏属性（`Hidden`）的 DLL 与合法白签名 EXE 并列于镜像根目录的侧载组合；主机行为层应对虚拟光驱盘符直接拉起的签名程序加载未签名或非原厂签名同目录 DLL 进行阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇依据原有样本档案及本地实样 `ValleyRAT_(SilverFox)_01154a7727e5ca63.iso` 静态核验整理）
* **真实下载样本**：
  * **MalwareBazaar 样本归档**：[https://bazaar.abuse.ch/sample/01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456/](https://bazaar.abuse.ch/sample/01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456/)（来源池：`live_malwarebazaar`；原档案记录交付名 `SOA.iso`）
  * **SHA-256**：`01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456`
  * **本地样本总库路径**：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/ValleyRAT_(SilverFox)_01154a7727e5_01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.zip`；`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/ValleyRAT_(SilverFox)_01154a7727e5ca63.iso`
  * **关联本地历史归档路径**：[01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.iso](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/01154a7727e5ca63/01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.iso)；[01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/01154a7727e5ca63054637cf0145aedd60be752288a2af7006bac5a9a8487456.zip)
