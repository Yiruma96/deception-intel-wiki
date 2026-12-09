# [APT] Molerats借Dropbox链接与加密外交诱饵RAR及XLL插件诱导中东政务人员点击运行IronWind案

* **攻击类型**：APT 定向鱼叉式网络钓鱼（劫持外交部真实邮箱发送阿拉伯语政经/冲突诱饵、地理围栏重定向、Dropbox 云盘投递 PPAM 宏加载项、Excel `.xll` 加载项附件及 RAR 内嵌白加黑侧载组件投递 IronWind 多阶段间谍载荷）
* **活跃时间与地区**：2023 年 7 月至 10 月（2023 年 7 月启用 PPAM+Dropbox 链路，8 月切换为 `.xll` 附件，10 月切换为 RAR 附件，2023 年 11 月 14 日披露；此前 2021 年 11 月至 2022 年 1 月曾采用地理围栏 RAR 链路投递 NimbleMamba）；聚焦中东与北非（MENA）政府机构（单次行动极度精准，每次针对不超过 5 家机构），服务于巴勒斯坦相关情报搜集目标
* **涉事软件与样本**：
  * **威胁组织 / 家族**：TA402（与 Molerats、Gaza Cybergang、Frankenstein、WIRTE 重叠）；初始访问下载器 `IronWind`（内部项目路径代号 `\tornado\`，含 Stage 1 `IA.pdb`、Stage 2 `stagerx64.pdb` 及 Stage 4 .NET `SharpSploit` 载荷 `KALV.pdb`）
  * **诱饵载体与滥用合法组件**：被攻陷的某国外交部真实邮箱账号；Dropbox 云盘托管恶意 Microsoft PowerPoint 加载项（`.ppam`）、Excel 加载项（`.xll`）附件、`.rar` 压缩包附件；合法系统/应用组件用于白加黑侧载（`timeout.exe` 侧载 `version.dll`、重命名的 `tabcal.exe` 侧载 `propsys.dll`、`gatherNetworkInfo.vbs`）、第三方 HTTP 端点服务 Request Inspector（用于回传 Base64 编码的初始主机信息）
  * **C2 与相关域名 / IP**：`theconomics[.]net`（2023 年 8 月解析至 `191.101.78[.]189`）、`inclusive-economy[.]com`、`healthcaption[.]com`
  * **样本哈希（SHA-256，共计 18 个）**：
    * `9b2a16cbe5af12b486d31b68ef397d6bc48b2736e6b388ad8895b588f1831f47`
    * `5d773e734290b93649a41ccda63772560b4fa25ba715b17df7b9f18883679160`
    * `19f452239dadcd7544f055d26199cb482c1f6ae5486309bde1526174e926146a`
    * `a4bf96aee6284effb4c4fe0ccfee7b32d497e45408e253fb8e1199454e5c65a3`
    * `26cb6055be1ee503f87d040c84c0a7cacb245b4182445e3eee47ed6e073eca47`
    * `cbb89aac5a2c93a02305846f9353b013e6703813d4b6baff8eb89ee938647af3`
    * `c98dc0b930ea67992921d9f0848713deaa5bba8b4ba21effd0b00595dd9ed28c`
    * `ac227dd5c97a36f54e4fa02df4e4c0339b513e4f8049616e2a815a108e34552f`
    * `6ab5a0b7080e783bba9b3ec53889e82ca4f2d304e67bd139aa267c22c281a368`
    * `e2ba2d3d2c1f0b5143d1cd291f6a09abe1c53e570800d8ae43622426c1c4343c`
    * `d8cde28cf2a5884daddf6e3bc26c80f66bc3737e426b4ba747d49d154999fbc1`
    * `81fc4a5b1d22efba961baa695aa53201397505e2a6024743ed58da7bf0b4a97f`
    * `3b2a6c7a39f49e790286185f2d078e17844df1349b713f278ecef1defb4d6b04`
    * `7bddde9708118f709b063da526640a4132718d3d638505aafce5a20d404b2761`
    * `883e035f893483b9921d054b3fa014cef90d90b10dcba7d342def8be2e98ce3c`
    * `4b0a48d698240504c4ff6275dc735c8162e57f92224fb1d2d6393890b82a4206`
    * `4018b462f2fcf1b0452ecd88ab64ddc5647d1857481f50fa915070f5f1858115`
    * `3d80ea70b0c00d12f2ba2c7b1541f7d0f80005a38a173e6962b24f01d4a2a1de`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（劫持外交账号发送高逼真阿拉伯语政经/时局诱饵）

* **行为序列与强迫交互**：
  1. **2023 年 7 月波次（经济合作主题）**：TA402 控制了一个此前已遭攻陷的某国外交部真实电子邮箱账号，向中东政府实体发送伪装成海湾合作委员会经济合作文件的鱼叉钓鱼邮件，邮件内附 Dropbox 共享链接。
  2. **2023 年 8 月波次（反恐制裁名单主题）**：攻击者继续使用同一被攻陷的外交部邮箱账号发送钓鱼邮件，将诱饵主题切换为反洗钱与反恐融资机构发布的“恐怖分子及实体名单”，直接附带恶意 Excel 加载项（`.xll`）文件以规避外链检测。
  3. **2023 年 10 月波次（巴以冲突会议报告主题）**：攻击者再度沿用被攻陷的外交部邮箱账号，紧贴地区实时热点发送关于加沙战争会议报告与建议的鱼叉邮件，并将投递载体调整为 `.rar` 压缩包附件。
* **真实诱骗原话 / 界面文案**：

> **【2023 年 7 月钓鱼邮件诱饵标题（阿拉伯语原文及直译）】**
> * `"برنامج التعاون الإقتصادي مع دول مجلس التعاون الخليجي 2023-2024"`（“2023–2024 年与海湾合作委员会国家的经济合作计划”）
>
> **【2023 年 8 月钓鱼邮件诱饵标题（阿拉伯语原文及直译）】**
> * `"قائمة الأشخاص والكيانات (المصنفة إرهابية) من قبل هيئة مكافحة غسيل الأموال وتمويل الإرهاب"`（“反洗钱和打击恐怖主义融资机构认定为恐怖分子的个人与实体名单”）
>
> **【2023 年 10 月钓鱼邮件诱饵标题（阿拉伯语原文及直译）】**
> * `"تقريــر وتوصيــات الـدورة (110) بخصوص الحرب على غزة"`（“关于加沙战争第 110 次会议的报告和建议”）

![阶段 1–2 实景（报告原图）：TA402 历史地理围栏钓鱼链示意图（发送钓鱼邮件、校验主机 IP、目标区域定向投递 RAR 恶意文件并安装 NimbleMamba，非目标 IP 重定向至合法新闻网站）](../assets/report_screenshots/p5_apt/www-proofpoint-com-3146ede794_0d881bd5.png)

#### 阶段 2：地理围栏校验与诱导下载/打开加载项或压缩包

* **行为序列与强迫交互**：
  1. **地理围栏过滤与合法文档掩护**：延续自 2020 年以来的战术，TA402 在外部链接中部署地理围栏（Geofencing）检测主机 IP；若访问者不处于目标地域或未通过校验，链接将把请求重定向至托管在合法文档平台上的诱饵文档或正规新闻站点，从而干扰安全沙箱与外围分析。
  2. **三种变体诱发终端交互**：
     * **Dropbox + PPAM 变体（7 月）**：处于目标地域的政务人员点击邮件中的 Dropbox 链接，从云盘下载恶意 Microsoft PowerPoint 加载项（`.ppam`）文件并打开。
     * **XLL 附件变体（8 月）**：收件人直接在邮件客户端或本地打开附带的 `.xll` 文件，并在 Microsoft Excel 弹出的加载项安全提示中允许运行该加载项。
     * **RAR 附件变体（10 月）**：收件人下载并解压 `.rar` 压缩包，随后在文件窗口中点击运行包内文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除邮件主题外的其他界面弹窗文本。

#### 阶段 3：宏/插件触发与合法系统程序白加黑侧载

* **行为序列与强迫交互**：
  1. **7 月 PPAM 宏释放与 `timeout.exe` 侧载**：恶意 `.ppam` 加载项内的宏代码执行后向磁盘释放三个文件——`version.dll`（即 `IronWind`）、合法系统程序 `timeout.exe` 以及 `gatherNetworkInfo.vbs`；随后通过 `timeout.exe` 侧载加载 `version.dll`（`IronWind`）。
  2. **8 月 `.xll` 加载与第三方端点外传信息**：Excel `.xll` 加载项直接加载 `IronWind`，并在初始感染过程中向第三方 HTTP 请求调试服务 **Request Inspector** 发送经过 Base64 编码的签到请求，将部分系统信息外传给攻击者。
  3. **10 月 RAR 解压与 `tabcal.exe` 侧载**：`.rar` 压缩包内包含一个经过重命名的合法系统工具 `tabcal.exe` 以及恶意 DLL `propsys.dll`（`IronWind`）；目标运行后由重命名的 `tabcal.exe` 侧载执行 `propsys.dll`，同样先向 Request Inspector 回传初始签到信息，再转向 C2 域名 `inclusive-economy[.]com`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：多阶段 Shellcode 与 SharpSploit 远控模块下发

* **行为序列与强迫交互**：
  1. **请求第二阶段 Shellcode**：`IronWind` 被侧载激活后，向 TA402 自控的 C2 域名 `theconomics[.]net`（2023 年 8 月分析时解析至 `191.101.78[.]189`）发起 HTTP GET 请求；C2 随之下发代表感染链第三阶段的 Shellcode。
  2. **反射式 .NET 加载与 WMI 侦察**：该第三阶段 Shellcode 利用反射式 .NET 加载器执行 WMI 查询收集主机环境信息，并充当多功能加载器拉取第四阶段载荷——一个基于 C# 后渗透利用库 `SharpSploit` 构建的 `.NET` 可执行程序。
  3. **定制 User-Agent 鉴权与 JSON C2 交互**：第四阶段 `.NET` 远控程序继续通过 HTTPS POST 与 GET 请求向 `theconomics[.]net` 通信并接收 JSON 格式响应，其请求头中携带特定认证用 User-Agent 字符串；该载荷内部还包含未启用代码段，显示 TA402 仍在持续迭代更新第五阶段后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

1. **未清理的 PDB 调试路径与开发模块划分**：
   * 样本构建中保留了内部项目路径 `\tornado\`，按功能拆分为 `IA`（IronWind 释放器）、`stager`（阶段加载 DLL）与 `KALV`（第四阶段 C# 远控载荷）：
     * VT Stage 1：`C:\Users\Win\Desktop\Reno\NewTor\27-07-2023\tornado\tornado\Payloads\BAR_33\I.A\out\IA.pdb`
     * July 2023 Stage 2：`C:\Users\User\Desktop\tornado\Payloads\WKS_10\I.A\out\stagerx64.pdb`
     * August 2023 Stage 1：`C:\Users\Win\Desktop\Reno\NewTor\27-07-2023\tornado\tornado\Payloads\BAR_38\I.A\out\IA.pdb`
     * August 2023 Stage 2：`C:\Users\Win\Desktop\Reno\NewTor\NewIA-Tornado-WithStealer\Payloads\KIL_03\I.A\out\stagerx64.pdb`
     * Stage 4：`K:\prj\WIP\C# - Payload\Client-Side\https\client-Divided\KALV\obj\Release\KALV.pdb`
2. **C2 通信鉴权与检测特征**：
   * 定制 HTTP User-Agent 鉴权格式：`"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:<tag>) Gecko/<auth> Firefox/3.15"`。
   * 官方披露的 YARA 狩猎规则：

```yara
rule TA402_PDB
{
    meta:
        author = "Proofpoint inc."
        description = "Finds TA402 related PDB paths"
        date = "2023-09-27"
    strings:
        $pdb1 = "C:\\Users\\Win\\Desktop\\Reno\\NewTor" ascii wide
        $pdb2 = "C:\\Users\\User\\Desktop\\tornado\\" ascii wide
        $pdb3 = "K:\\prj\\WIP\\C# - Payload\\Client-Side\\https\\client-Divided\\KALV\\obj\\Release\\KALV.pdb" ascii wide
        $pdb4 = "K:\\prj\\WIP\\C# - Payload\\Client-Side" ascii wide
    condition:
        any of them
}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TA402 Targets Middle East Entities with IronWind Malware | Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/ta402-uses-complex-ironwind-infection-chains-target-middle-east-based-government)
