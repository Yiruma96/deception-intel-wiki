# [sample] Windows NetSupport / SnappyClient（90bba4c2）伪装 EdgeSecure 极简 10KB MSI 投放商业 RMM 样本剖析

* **攻击类型**：高危权限诱导 · 微型 MSI 下载器伪装开发者客户端投放商业 RMM 远控（`NetSupport` / `SnappyClient`）
* **活跃时间与地区**：首次捕获日期 `2026-11-05`（来源：MalwareBazaar 在野样本）· MalwareBazaar 关联诱饵标签 `github-desktop-ug`，具体受害地区分布与发案规模未在单包档案中披露
* **涉事软件与样本**：原始交付文件 `helm3301.msi`（`10,752` 字节，约 `10 KB`）；情报记录伪装品牌 `GitHub Desktop`（分发侧诱饵标签 `github-desktop-ug`）与产品属性名 `EdgeSecure 1.0`（`ProductCode={E086DFBD-A953-4289-AB93-C5DB481968BC}`，内含占位构件 `F1note.txt`）；关联远控家族 `NetSupport (SnappyClient)`（`client32.exe`）；情报记录外联下载 URL `hxxps://ohwcadvisor[.]com/takefiles/US/AutoAppSetup[.]exe` 及 C2 地址 `23[.]94[.]252[.]99`、`31[.]56[.]53[.]146`；SHA-256 `90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7`（本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/NetSupport_(SnappyClient)_90bba4c2d5e0_90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/NetSupport_(SnappyClient)_90bba4c2d5e07c42.msi`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿 GitHub Desktop 开发者工具分发引流

* **行为序列与强迫交互**：
  1. 根据 MalwareBazaar 关联情报标签（`github-desktop-ug`），攻击者借助仿冒 `GitHub Desktop` 的开发者工具下载渠道诱导目标下载名为 `helm3301.msi` 的安装器。
  2. 为规避邮件网关与浏览器直接下载 `.exe` 可执行文件触发的高危阻断，攻击者将初始入口压缩为仅 `10,752` 字节（约 10 KB）的极简 `.msi` 容器，降低下载阶段的体积异常与直接落地风险。
* **真实诱骗原话 / 界面文案**：原文未披露伪 GitHub Desktop 分发页面的具体文本（10 KB MSI 容器自身未内嵌用户可读网页文案）。

![阶段 1 实景（机制参照）：Windows 远程协助与带外支持诱导场景参考（图中展示 Windows Quick Assist 窗口“Get help”，提示“Let someone you trust view your screen or take control of your PC.”，用于参照攻击者以技术支持或配套软件安装名义引导受害者在 Windows 端启动安装包的入口场景）](../../assets/samples/windows/ref_lab_win_remote_assist_step1_code.png)

#### 阶段 2：伪装安全组件命名降低 UAC 安装防线（机制序列参照）

* **行为序列与强迫交互**：
  1. 受害者双击运行 `helm3301.msi` 后，由系统 `msiexec.exe` 解析安装表并请求服务安装权限。
  2. 按既有分析记录，该安装器在产品元数据中将其名称包装为安全工具 `EdgeSecure 1.0`，借“安全防护/开发辅助组件”名义削弱用户在安装授权弹窗阶段的戒心并放行安装。
* **真实诱骗原话 / 界面文案**：本 10 KB MSI 样本原始字节表层未直接暴露可读 GUI 欺骗正文；同序列合法商业安装程序触发的系统 UAC 确认框形态如下参照图所示。

![阶段 2 实景（机制参照）：Windows 11 合法发布者签名 UAC 授权确认弹窗（图中展示已验证发布者签名的 User Account Control 弹窗，询问“Do you want to allow this app to make changes to your device?”并显示 Verified publisher 与 Yes / No 按钮，用于参照商业 RMM 滥用序列中用户在系统授权框点击放行的交互形态）](../../assets/samples/windows/ref_official_win11_uac_signed_consent.png)

#### 阶段 3：微型 MSI 服务表拉取远端可执行体

* **行为序列与强迫交互**：
  1. 依据归档情报链，安装器放行后由 `msiexec.exe` 触发 `wscript` 自定义动作，向 `hxxps://ohwcadvisor[.]com/takefiles/US/AutoAppSetup[.]exe` 发起外连下载请求。
  2. 第二阶段安装包 `AutoAppSetup.exe` 落地执行，在终端静默部署完整的 `NetSupport`（`SnappyClient` / `client32.exe`）商业远程控制客户端并注册后台系统服务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程由 `msiexec` 与脚本在后台拉取执行）。

#### 阶段 4：商业 RMM 代理上线 C2 实现持久化远控

* **行为序列与强迫交互**：
  1. `NetSupport` 代理完成服务安装后，向攻击者配置的远程控制网关回连（情报记录关联 C2 地址为 `23[.]94[.]252[.]99` 与 `31[.]56[.]53[.]146`）。
  2. 攻击者随即通过远控面板获取受害终端的实时桌面查看、键盘鼠标接管、文件读写与凭据窃取能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（机制参照）：商业 RMM 远程运维接管控制台机制参照（图中为 SimpleHelp 技师端控制台实景，左侧展示设备树与在线状态，中部展示受控端桌面缩略图与操作栏，用于参照 NetSupport 代理落地并回连控制端后攻击者获得的桌面接管能力，非 NetSupport 专属面板）](../../assets/samples/windows/official_rmm_simplehelp_ui.png)

---

### 真实样本静态逆向与代码对抗特征

* **极简微型 OLE2/MSI 容器实测结构**：
  * 本地解包实样 `90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi` 实测总大小仅 `10,752` 字节（约 `10 KB`），可打印字符比例 `0.875`。
  * 直接检查 OLE2/MSI 数据库结构可确认其包含标准系统服务部署表与内嵌压缩流：
    * MSI 数据库表结构命中：`ServiceInstall`、`ServiceControl`、`Password`、`Arguments`。
    * 内嵌归档流命中：`cab1.cab`。
* **情报属性与静态边界核验**：
  * 原归档情报记录了分发侧 `github-desktop-ug` 诱饵、产品伪装 `EdgeSecure 1.0`（`ProductCode={E086DFBD-A953-4289-AB93-C5DB481968BC}`）、`F1note.txt`、`wscript` 拉取 `AutoAppSetup.exe` 及后续 `NetSupport` 载荷。
  * 在对 `helm3301.msi`（`10,752` 字节）进行的直接静态表层字节核验中，可见服务安装表结构与 `cab1.cab` 容器特征，但未在未解压 CAB 的明文表层字符串中直接发现 `NetSupport`、`EdgeSecure`、`GitHub Desktop` 或 `wscript` URL 明文；其核心静态特征表现为**超小体积（10 KB）OLE2 MSI 服务安装壳 + 内嵌 CAB 分离投递**结构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7`）：[bazaar.abuse.ch/sample/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7/](https://bazaar.abuse.ch/sample/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7/)
  * 样本总库归档（原始加密归档）：[NetSupport_(SnappyClient)_90bba4c2d5e0_90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/raw_archives/NetSupport_(SnappyClient)_90bba4c2d5e0_90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.zip)
  * 样本总库归档（解包载荷）：[NetSupport_(SnappyClient)_90bba4c2d5e07c42.msi](file:///c:/my_huawei/端安全检测智能体/样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Windows/malicious_samples/payloads/NetSupport_(SnappyClient)_90bba4c2d5e07c42.msi)
  * 调研语料本地路径：[90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/90bba4c2d5e07c42/90bba4c2d5e07c42ebd2df49c2387a2a73bac01c970ddc9b7a98030c825b04a7.msi)
