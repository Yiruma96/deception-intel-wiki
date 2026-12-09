# [sample] Windows 2026-10 FakeCaptcha 七维硬件指纹门控与 VoidTools 自启参数滥用加载器实样（7623bd07）

* **攻击类型**：ClickFix 命令诱导 · 硬件指纹服务端门控与合法工具自启参数滥用持久化
* **活跃时间与地区**：首次捕获日期 `2026-10-12`（来源：`live_malwarebazaar` 在野单包样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪装滥用工具 `VoidTools` `Everything.exe`（投递包名 `Everything-1.5.0.1423b.x64.zip`，落地目录 `%LOCALAPPDATA%\Programs\VoidTools`）；恶意家族 `FakeCaptcha-EverythingPersist-PS1`；原始样本名 `pidor.ps1`（`898` 字节纯明文 PowerShell 脚本）；远控门控端点（已去活）`hxxps://wall[.]casajuanchos[.]com/d/<BASE64_FP>`；SHA-256 `7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游假人机校验触发运行框执行入口

* **行为序列与强迫交互**：
  1. 按归档脉络，攻击者在上游伪造人机校验页面（FakeCaptcha）诱导受害者通过 `Win + R` 运行框执行恶意脚本，拉起当前 `898` 字节明文 PowerShell 载荷 `pidor.ps1`。
  2. 本单包实样仅包含终端侧执行的 PowerShell 加载器本体，前端诱饵网页未包含在当前文件内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本单包样本不含上游网页前端界面文本）。

#### 阶段 2：七维宿主硬件指纹采集与服务端沙箱过滤

* **行为序列与强迫交互**：
  1. 脚本启动后创建 `%LOCALAPPDATA%\Programs\VoidTools` 目录，并分别查询注册表加密标识（`MachineGuid`）、环境变量（计算机名、用户名）以及 WMI 硬件对象（`C:` 盘卷序列号、BIOS 厂商、主机型号与显卡名称 `Win32_VideoController`）。
  2. 脚本将上述七维字段按固定分隔符拼接并执行 UTF-8 Base64 编码，直接作为 URL 路径参数向远端域名 `hxxps://wall[.]casajuanchos[.]com/d/` 发起静默下载请求，由服务端核验显卡及主机特征以筛除虚拟化沙箱分析环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全流程在无交互静默状态完成采集与请求）。

#### 阶段 3：伪装文件释放与借合法工具参数建立驻留

* **行为序列与强迫交互**：
  1. 通过服务端环境校验后，载荷将返回压缩包保存为 `Everything-1.5.0.1423b.x64.zip` 并解压至 `%LOCALAPPDATA%\Programs\VoidTools`。
  2. 脚本随即调用目录内 `Everything.exe`，先后传入官方开机自启安装参数与后台启动参数完成登录态持久化，并清理原始压缩包以减少落盘痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：后续载荷执行与远控窃密边界

* **行为序列与强迫交互**：
  1. `Everything.exe` 启动后作为木马化或侧载宿主在目标终端持续驻留；由于远端动态下发的 `Everything-1.5.0.1423b.x64.zip` 内部组件未落入本单包样本，具体二阶段远控或窃密功能取决于服务端实际下发内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **七维硬件指纹 URL 门控架构**：脚本联合采集显卡型号、BIOS 厂商、机型、系统盘卷序列号与 `MachineGuid` 并编码嵌入请求路径，将反沙箱判定迁移至服务端，避免在本地明文脚本中暴露虚拟机检测特征字符串与固定载荷直链。
* **合法工具规范化参数驻留隐蔽性**：脚本未直接向传统系统启动项写入高危脚本命令，而是借助 `VoidTools` 知名索引工具的自启安装参数在用户态本地应用目录建立持久化入口，降低常规自启项异常告警概率。
* **防御缓解要点**：重点拦截在短时窗口内连续枚举硬件/显卡 WMI 对象并向非常规域名路径提交编码指纹的脚本进程，并对用户可写目录下非官方签名的伪装高频工具自启注册行为实施行为阻断。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于 MalwareBazaar 在野单包实样 `pidor.ps1` 的静态逆向重构档案；关联诱骗背景可参见 [ClearFake 仿 Google reCAPTCHA 人机校验弹窗分步图文诱开终端粘贴命令](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20ClearFake%E4%BB%BFGoogle%20reCAPTCHA%E4%BA%BA%E6%9C%BA%E6%A0%A1%E9%AA%8C%E5%BC%B9%E7%AA%97%E5%88%86%E6%AD%A5%E5%9B%BE%E6%96%87%E8%AF%B1%E5%BC%80%E7%BB%88%E7%AB%AF%E7%B2%98%E8%B4%B4%E5%91%BD%E4%BB%A4.md)）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52`）：[bazaar.abuse.ch/sample/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52/](https://bazaar.abuse.ch/sample/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52/)
  * 样本总库归档（原始加密归档）：[FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip`）
  * 样本总库归档（解包载荷）：[FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1`）
  * 调研语料本地路径：[7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7623bd07f235e996/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.ps1) / [7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip)
