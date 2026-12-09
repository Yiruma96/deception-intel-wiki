# [APT] Kimsuky 冒充外交智库借云盘 Word 文档诱导点击启用宏实施侦察案

* **攻击类型**：高危权限诱导 · 冒充学者与外交智库的鱼叉式邮件投递及 Office 宏启用诱导（`BabyShark` / `ReconShark` 间谍侦察链路）
* **活跃时间与地区**：2018 年 11 月起（`BabyShark` 早期行动，Unit 42 于 2019 年 2 月披露）持续至 2022 年底—2023 年 5 月（`ReconShark` 全球行动，SentinelLABS 追踪至 2025 年 4 月更新） · 覆盖北美（美国）、欧洲与亚洲，重点针对关注朝鲜半岛及东北亚核安全议题的智库、研究型大学、政府机构及朝鲜情报分析机构（如 Korea Risk Group, KRG）
* **涉事软件与样本**：
  * **攻击组织**：Kimsuky（朝鲜国家支持 APT 组织，关联 `KimJongRAT` 与 `STOLEN PENCIL`）
  * **诱饵文档与加载器样本**：
    * `Research Proposal-Haowen Song.doc`（SHA-1：`86a025e282495584eabece67e4e2a43dca28e505`，加密 `.doc` 诱饵；内含恶意宏 SHA-1：`c8f54cb73c240a1904030eb36bb2baa7db6aeb01`）
    * `Oct_Bld_full_view.docm`（SHA-256：`9d842c9c269345cd3b2a9ce7d338a03ffbf3765661f1ee6d5e178f40d409c3f8`，`BabyShark` 宏文档代表样本）
    * 盗用代码签名测试加载器（SHA-256：`6f76a8e16908ba2d576cf0e8cdb70114dcb70e0f7223be10aab3a728dc65c41c`，复用 `STOLEN PENCIL` 行动被盗签名证书）
  * **发信与云盘投递地址**：`yonsei[.]lol`（钓鱼发信域）、Microsoft OneDrive 外链 `1drv[.]ms/u/s!AvPucizxIXoqedcUKN647svN3QM?e=K6N1gT`
  * **C2 与载荷基础设施**：`rfa[.]ink`（`/bio/`、`/bio433ertgd12/`、`/bio234567890rtyui/` 路径动态轮换）、`mitmail[.]tech`（`/gorgon/`）、`newshare[.]online`、`tdalpacafarm[.]com`（Hosting 托管商多位于 NameCheap LiteSpeed 服务器，关联早期凭据钓鱼域 `com-change[.]info`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：冒充核安全学者与政治科学家发送高度定制鱼叉邮件

* **行为序列与强迫交互**：
  1. 在 2018—2019 年 `BabyShark` 行动中，攻击者注册与目标智库核安全顾问同名的公共邮箱，围绕朝鲜无核化议题向正筹备相关会议的美国高校及国家安全智库发送钓鱼邮件。
  2. 在 2023 年 `ReconShark` 行动中，攻击者改用 `yonsei[.]lol` 域名，冒用真实政治科学家的姓名与专业背景，结合中朝核议程及俄乌战争等时政热点向 Korea Risk Group（KRG）员工及欧亚美研究机构发信。
  3. 邮件格式严谨、措辞贴合学术交流习惯，甚至在部分诱饵文档中嵌入从此前已沦陷智库窃取的非公开内部资料，进一步提升可信度。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Unit 42 与 SentinelLABS 报告指出，钓鱼邮件伪装成美国在职核安全顾问或真实政治科学家发出的学术与政策研讨往来信件，主题紧扣朝鲜核问题、中朝核议程及区域安全提案，并附带解密密码以引导收件人打开受保护文档。

#### 阶段 2：引导点击 OneDrive 云盘链接下载加密 Word 文档

* **行为序列与强迫交互**：
  1. 为规避邮件网关附件查杀，`ReconShark` 行动不再直接附加恶意宏文档，而是在正文中嵌入微软 OneDrive 分享短链（如 `1drv[.]ms/u/s!AvPucizxIXoqedcUKN647svN3QM?e=K6N1gT`）。
  2. 受害者点击链接后下载带密码保护的 Word 文档（如 `Research Proposal-Haowen Song.doc`），并输入邮件提供的密码解密打开文档。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段独立网页或云盘界面文案。

#### 阶段 3：诱导绕过 Office 安全提示启用恶意宏执行

* **行为序列与强迫交互**：
  1. 受害者在 Microsoft Word 中打开受保护的诱饵文档时，Office 默认拦截外部文档宏执行并显示安全警告栏。
  2. 攻击者结合「加密研究提案/内部会议材料需启用编辑或内容方能正常浏览」的上下文，诱导目标点击启用宏；`BabyShark` 在打开文档（`AutoOpen`）时触发，而 `ReconShark` 则将宏触发时机延后至**关闭文档事件**以降低用户即时察觉风险。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 报告指出，受感染文档依赖目标受害者在打开或浏览后允许运行恶意宏（如关闭文档时激活），从而触发底层脚本拉取并部署侦察载荷。

#### 阶段 4：无文件内存侦察、安全软件指纹识别与模板劫持驻留

* **行为序列与强迫交互**：
  1. **`BabyShark` 分支**：宏通过 `mshta` 加载远端 `.hta` 载荷，写入注册表降低 Word/Excel（14.0/15.0/16.0）全部未来宏安全级别（`VBAWarnings=1`），采集主机信息至 `%AppData%\Microsoft\ttmp.log`，经 `certutil` 编码后上传 C2，并利用 `Command Processor\AutoRun` 与计划任务持久化。
  2. **`ReconShark` 分支**：取消磁盘暂存，直接通过 WMI 在内存中查询电池状态与运行进程，重点识别终端部署的防护软件（如 `ntrtscan.exe`、`mbam.exe`、`NortonSecurity.exe`、`avpui.exe`），将侦察结果存入字符串变量并通过 HTTP POST 回传至 `rfa[.]ink/bio/r.php` 或 `mitmail[.]tech/gorgon/r.php`。
  3. **按需精准投递与劫持驻留**：C2 根据受害端运行的安全软件类型，动态下发对应规避载荷（如后缀伪装为 `.gif` 的 `t1.hta`、VBS、Batch、DLL 或定制 Office 模板 `dot_eset.gif`/`dot_v3.gif`/`dot_kasp.gif`/`dot_avg.gif`），并篡改浏览器及邮件客户端快捷方式（`msedge.exe`、`chrome.exe`、`outlook.exe`、`whale.exe`、`firefox.exe`）或替换默认 Word 模板 `%AppData%\Microsoft\Templates\Normal.dotm` 实现长期持久化，最后写入 `%AppData%\1`（内容为 `ss` 或 `sss`）标记执行完成。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **触发时机与无文件化演进**：早期 `BabyShark` 通过 `AutoOpen()` 调用远程 HTA 并落盘 `%AppData%\Microsoft\ttmp.log`（与 `KimJongRAT` 路径一致）；演化后的 `ReconShark` 改用文档关闭事件触发宏，内嵌简易字符串加密保护下载指令，并将 WMI 采集的进程及硬件信息直接保留在内存变量中通过 HTTP POST 上报。
* **防御进程指纹适配机制**：`ReconShark` 根据终端探测到的安全进程（Trend Micro、Malwarebytes、Norton、Kaspersky 等）分支请求不同扩展伪装名（`*.gif` 实为 VBS/Batch/DLL/DOTM），并在 C2 端动态更换目录名（`/bio/` ↔ `/bio433ertgd12/` ↔ `/bio234567890rtyui/`）或对非预期访问直接重定向至微软官网以对抗安全研究员追踪。
* **双路径隐蔽持久化**：一方面修改常用浏览器与 Outlook 桌面快捷方式（LNK）目标参数使正常启动伴随恶意执行；另一方面远程覆盖 `%AppData%\Microsoft\Templates\Normal.dotm`，使后续任意 Word 启动均自动加载恶意宏模板。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne Labs: Kimsuky Evolves Reconnaissance Capabilities in New Global Campaign (ReconShark)](https://www.sentinelone.com/labs/kimsuky-evolves-reconnaissance-capabilities-in-new-global-campaign)
  * [Palo Alto Networks Unit 42: New BabyShark Malware Targets U.S. National Security Think Tanks](https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks)
