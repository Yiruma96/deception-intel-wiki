# [事件] OXLoader假冒品牌版权侵权投诉PDF引导下载篡改OBS Studio组件压缩包侧加载木马案

* **攻击类型**：高危权限诱导 · 版权侵权投诉/假激活器诱饵与合法组件 DLL 侧加载（`OXLoader`）
* **活跃时间与地区**：2026 年 6 月（Elastic 首次通过 Google Ads 捕获 `CASTLESTEALER` 分发链）至 2026 年 11 月（Malwarebytes 披露多起 DLL 劫持新变种战役） · 全球（样本语言反分析检查显式避让俄罗斯 `0x419` 及独联体地区 `GeoID`） · 具体感染量与金额未披露
* **涉事软件与样本**：
  * **恶意家族与载荷**：`OXLoader` 加载器、二阶段 `Donut Loader`、三阶段 `LOLD` 下载器（互斥量 `LOLD_`）、`GhostedHollowing` 注入模块；最终投递载荷涵盖 `Remcos`、`OverLord`、`PureRAT`、`Lunex Stealer`、`LOLD`、`Hermes`、`CASTLESTEALER`
  * **被滥用合法可执行程序与劫持/注入 DLL**：Microsoft 应用（如 `WinWord.exe` 改名为双扩展名 `Travel_Point_Conditions.docx.exe`、`evidence_of_violation.docx.exe`）、`Steam`、`OBS Studio`、PDF/Word 阅读器、Take-Two Interactive Software 合法可执行文件（如仿冒激活器 `fl studio pro.exe`）；劫持 DLL 包括 `Qt5Widgets.dll`、`Qt6Core.dll`、`SDL3.dll`、`UnityPlayer.dll`、`ANCUtility.dll`、`dbghelp.dll`、`msvcr100.dll`、`WindowsCodecs.dll`；注入宿主 DLL 包括 `awindows.storage.dll`（`windows.storage.dll`）、`windows.StateRepository.dll`、`wmp.dll`、`mshtml.dll`、`ieframe.dll`；加密 Shellcode 载体包括 `manifest.json`、`Dependencies.manifest`、`titles.png`
  * **涉案压缩包与脚本**：`Evidence_of_Violation.zip`、`oz-cloud.zip`、`lskg9021oasIgfwqow2.zip`、超长文件名 `.bat` 批处理脚本（如 `Photo_{RANDOM NUMBERS}_Product_Review_Order_Front_Back_PDF.bat` 等）；诱饵文件 `Professional_Seller_Information_Form.pdf`
  * **分发域名/URL 与 C2**：分发域 `guestsisfilesjpmp[.]com`、`wovplaying[.]help`、`biklonasmain[.]net`、`videohostinginsort[.]net`、`videovisitors[.]com`、Google Sites、GitLab；分发 URL `oz-cloud[.]com/oz-cloud[.]zip`、`smartkitcheneg[.]com/lskg9021oasIgfwqow2[.]zip`；`LOLD` C2 IP `217[.]60[.]102[.]123`、`91[.]92[.]243[.]204`（观测端口 `8093`、`8080`、`8700`）
  * **关键样本 MD5 哈希**：
    * `AC8547F5AF42DC6932367EBCB162FB0E`（被篡改的 `UnityPlayer.dll`）
    * `A9D620B690F84D552986A4872D57849E`（加密 Shellcode 文件 `manifest.json`）
    * `B97730BA59B158F400E67050406CB3EA`（解密后的 Shellcode）
    * `27b3fd4a4ac2c2f62f7b175ca904c8f7`（Donut 模块 / PE 加载器）
    * `5A0B0BAE87A464228398696517FCF6F5`（`LOLD` 载荷）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（侵权投诉邮件 PDF / Google Sites / GitLab 假激活器）

* **行为序列与强迫交互**：
  1. **变体 A（品牌版权侵权投诉邮件与 PDF 诱饵）**：受害者（多针对商业卖家或账号管理员）收到一封附带 PDF 文档的电子邮件，信中谎称受害者账号存在两起“未经授权复制品牌知识产权”的投诉，威胁若不及时提交核查表单将中断其账户。
  2. **变体 B（Google Sites 违规证据站）**：攻击者使用不同标题和视觉设计的 Google Sites 页面伪装合规核查门户，诱导下载名为 `Evidence_of_Violation.zip` 的压缩包。
  3. **变体 C（GitLab 假冒软件激活器/破解工具）**：攻击者在 GitLab 仓库托管假冒流行软件的激活器与破解包（如仿冒 FL Studio Pro 激活器），吸引寻求激活工具的用户主动下载。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼 PDF 版权侵权投诉诱导文案（实景截图提取）】**
> * `"Dear Business Owner, All details regarding the case can be found on the page below. Kindly complete and return the form as soon as possible. Please note that only the Business Owner or an authorized Account Administrator can access this section. Use the page below to access the form and the step-by-step video guide: ... Locate and open the form, then select “Extract All.” Once completed, you can open and view the form. This action is required because we have received two complaints alleging unauthorized copying of brand intellectual property associated with your account. To continue our review, we require the completed form and any requested supporting information. We kindly ask that you complete and return the form at your earliest convenience to avoid any interruption to your account. If you experience any issues accessing the form, please let us know, and we will be happy to assist you further. Thank you for your prompt attention and cooperation."`（直译：尊敬的企业主：有关此案的所有详情均可在下方页面查看。请尽快填写并提交该表单。请注意，仅企业主或经授权的账户管理员可访问此区域。请使用下方页面获取表单及分步视频指南：……找到并打开表单，然后选择“全部提取（Extract All）”。完成后即可打开并查看表单。因我们已收到两起指控贵账户存在未经授权复制品牌知识产权的投诉，您必须完成此操作。为继续审查，我们需要您填写完整的表单及所要求的支持信息。请您尽早填写并交回表单，以免您的账户被中断。若在访问表单时遇到任何问题，请告知我们，我们将乐意为您提供进一步协助。感谢您的及时关注与配合。）

![阶段 1 实景（报告原图）：假冒品牌版权侵权投诉邮件附件 PDF 诱导下载并“全部提取”恶意压缩包](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-82eb1e7bc2_a82ac53f.png)

#### 阶段 2：诱导解压与双扩展名/合法组件混杂投递

* **行为序列与强迫交互**：
  1. 受害者依 PDF 内指引点击链接下载恶意 ZIP 压缩包，并按要求在 Windows 资源管理器中点击“Extract All（全部提取）”。
  2. 压缩包内包含多个看似正常的合法文件与运行库组件以降低受害者警觉：在侵权表单变体中，将合法微软组件 `WinWord.exe` 伪装为 `Travel_Point_Conditions.docx.exe` 或 `evidence_of_violation.docx.exe` 等双扩展名可执行文件；在 OBS Studio / Steam / 激活器变体中，目录内捆绑正版签名的 `OBS Studio`、`Steam` 或 Take-Two Interactive Software 主程序以及被篡改的同名 DLL（如 `WindowsCodecs.dll`、`Qt5Widgets.dll`、`Qt6Core.dll`、`SDL3.dll`、`UnityPlayer.dll`、`msvcr100.dll` 等）。部分变体则直接投放超长名称 `.bat` 批处理脚本，运行后再从远程站点拉取恶意 ZIP。
* **真实诱骗原话 / 界面文案**：

> **【诱骗指令与双扩展名伪装文件名】**
> * 引导操作提示：`"Extract All."`（直译：全部提取）
> * 压缩包与伪装文件名：`"Evidence_of_Violation.zip"`（直译：违规证据压缩包）、`"Travel_Point_Conditions.docx.exe"`（直译：旅行积分条款.docx.exe）、`"evidence_of_violation.docx.exe"`（直译：违规证据.docx.exe）

#### 阶段 3：双击运行合法主程序触发 DLL 侧加载与诱饵 PDF 掩护

* **行为序列与强迫交互**：
  1. 受害者双击运行上述伪装表单可执行文件或破解激活器主程序。
  2. 合法签名程序启动时自动加载同目录下的恶意篡改 DLL（如 `WindowsCodecs.dll`、`msvcr100.dll` 或 `UnityPlayer.dll`），通过 DLL 劫持接管执行流并在后台解密执行 `OXLoader`。
  3. 为打消受害者疑虑，恶意链在后台启动的同时会向受害者弹出一份假冒业务核查 PDF 文件（如在 Adobe Acrobat Reader 64-bit 中打开的 `Professional_Seller_Information_Form.pdf`），展示一份看似正规的“Seller Information Form（卖家信息表）”，引导受害者继续填写企业名称、EIN 税号、商业注册号等业务信息以掩盖后台木马执行。
* **真实诱骗原话 / 界面文案**：

> **【诱饵 PDF 界面文案（实景截图提取）】**
> * 窗口文件名与标题：`"Professional_Seller_Information_Form.pdf"` / `"Seller Information Form"`（直译：专业卖家信息表.pdf / 卖家信息表）
> * 正文表单引导：`"Please complete all required information below. This is a generic seller information form for business verification purposes."`（直译：请在下方填写所有必填信息。这是一份用于商业核验目的的通用卖家信息表。）

![阶段 3 实景（报告原图）：恶意程序触发 DLL 劫持后在后台执行的同时弹出假冒专业卖家信息验证 PDF 掩护](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-82eb1e7bc2_6d8c27d1.png)

#### 阶段 4：环境反分析过滤、持久化驻留与多阶段窃密/远控载荷收割

* **行为序列与强迫交互**：
  1. `OXLoader` 执行反分析与地域白名单自检：若检测到沙箱/虚拟化环境则通过 `cmd` 关机或跳转至无效地址崩溃退出；同时检测系统 `GeoID` 与界面语言（避开俄罗斯 `0x419` 及多个独联体国家）。
  2. 通过检测后，木马将核心文件（如 `fl studio pro.exe`、`unityplayer.dll`、`manifest.json`、`awindows.storage.dll`）复制到 `C:\ProgramData\{随机 7 字符}\` 目录，并执行高度混淆的 `cmd` 命令写入 `HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce` 注册表键值（如 `"NAAHjWuOj"`）实现自启并拉起复制后的主程序。
  3. 载荷加载合法数字签名的 `awindows.storage.dll` 进入内存后，利用解密自 `manifest.json` 的 Shellcode 覆写其新增 `.text` 节区并跳转（`call r12`）执行 `Donut Loader`，进而解压运行混淆 PE 加载器及 `LOLD` 下载器。
  4. `LOLD` 借助 `GhostedHollowing` 等进程镂空注入技术向端口 `8093`/`8080`/`8700` 的 `Hermes` 相关 C2 服务器回传设备状态并拉取模块化载荷（`Remcos`、`OverLord`、`PureRAT`、`Lunex Stealer`、`Hermes` 等），最终窃取浏览器保存密码与其他敏感数据，或建立长期远程控制通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段向受害者展示的界面诱骗文案。

---

### 真实样本静态逆向与代码对抗特征

* **超长伪装批处理文件名模式（部分变体替代 EXE/DLL 直投）**：
```text
Photo_{RANDOM NUMBERS}_Product_Review_Order_Front_Back_PDF.bat
Form_Video_{ RANDOM NUMBERS }_Review_Front_Back_{RANDOM_NUMBERS}_Review_Front_Back.bat
Case_Form_Video_{RANDOM NUMBERS}_Review_Front_Back_{RANDOM_NUMBERS}_Review_Front_Back.bat
```

* **字符串解密与反混淆机制（基于 Sogen 模拟器还原）**：
  * 一阶段劫持 DLL（`UnityPlayer.dll` 在 `0x18054485b` 处 `jmp` 至 `0x1807a3372` 解密例程）采用不透明谓词（Opaque Predicates）、控制流平坦化（CFF）及混合布尔算术（MBA）高度混淆。
  * 函数 `0x1807a2282` 使用公式 `input1 ^ (input2 + 0x33fda)` 解密关键数据；函数 `0x1807a2624` 负责按 8 字节分块循环解密完整字符串。

* **环境检测与地域过滤指标（函数 `0x1807999c2`）**：
  * **虚拟化网络 API 探针**：向 `WNetAddConnection2W` 与 `WNetGetResourceParentW` 传入无效参数，检查 `LastErrorValue` 是否分别为 `ERROR_BAD_NET_NAME (67)` 与 `ERROR_INVALID_ADDRESS (487)`。
  * **硬件与刷新率门槛**：`NumberOfProcessors >= 3`；调用 PowerShell 检查显示器刷新率 `>= 20 Hz`：
```powershell
powershell "Get-WmiObject Win32_VideoController | Select-Object -ExpandProperty CurrentRefreshRate"
```
  * **地域与语言规避**：调用 `GetUserGeoID` 比对 `5`（阿塞拜疆）、`7`（亚美尼亚）、`29`（白俄罗斯）、`137`（哈萨克斯坦）、`130`（吉尔吉斯斯坦）、`152`（摩尔多瓦）、`203`（俄罗斯）、`228`（塔吉克斯坦）、`247`（乌兹别克斯坦）、`238`（土库曼斯坦）；调用 `GetUserDefaultUILanguage` 比对 `0x419`（俄罗斯）。

* **落地目录与混淆 `RunOnce` 持久化命令**：
```text
C:\ProgramData\{Random 7 characters}\ fl studio pro.exe
C:\ProgramData\{Random 7 characters}\unityplayer.dll
C:\ProgramData\{Random 7 characters}\manifest.json
C:\ProgramData\{Random 7 characters}\awindows.storage.dll
```
```cmd
cmd /c cmd /C"set XG=n\&&set N8C=\Software\Mic&&set N5bM=r&&set 7Xg4=RunOnce /t REG_SZ /f&&set hjaB=re&&set wj= add&&set G7E=rentVersio&&set 3uc=rosoft\Windows\Cu&&set NF= HKCU&&set fD6k=g&&call set ku8m=%hjaB%%fD6k%%wj%%NF%%N8C%%3uc%%N5bM%%G7E%%XG%%7Xg4%&&call %ku8m% /v "NAAHjWuOj" /d "C:\ProgramData\fjwgyNK\ fl studio pro.exe""
```

* **多阶段内存注入与 C2 通信特征**：
  * `awindows.storage.dll` 磁盘态保留原始合法数字签名并携带额外 `.text` 节区；经 `LoadLibraryA` 载入内存后被解密自 `manifest.json` 的 Shellcode 覆盖并执行 `call r12`，通过 Donut Loader 释放 APLib 压缩的 PE 加载器（含自定义 `.text0` 与 `.mscfg` 节区，使用自定义 SplitMix64 XOR 算法解密配置）。
  * 解密字符串含 `payload launch: GhostedHollowing backend`、`Self-donor direct module target selected`、`ElevatedGhostedHollowing`、`GhostedHollowingSelfDonor`、`GhostedHollowingLaunchPayloadElevatedSelfDonor returned failure`。
  * 关联 `Hermes` 家族 HTTP 请求路径（端口 `8093`、`8080`、`8700`）：`/chunks/p_{RANDOM}/{different numbers}.bin`、`/ws/publisher?deviceId=`、`/files?prefix=inbox/`、`/api/client/report`、`/api/modules/pins`、`/api/modules/client-recovery/1.1.8`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [OXLoader abuses DLL hijacking to distribute different malware families - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/11/oxloader-abuses-dll-hijacking-to-distribute-different-malware-families)
