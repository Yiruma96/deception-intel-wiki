# [sample] 2026-06 朝鲜 Kimsuky 凯撒混淆反虚拟机侦察与远控脚本（5vyvx4z1.mhq.ps1）

* **攻击类型**：APT 二阶段主机侦察与远控植入（PowerShell 反沙箱检测 + 伪装浏览器外联）
* **活跃时间与地区**：2026-06-19（首次捕获） · 朝鲜相关定向投递活动 · 单包本地实证样本（体积 `40,404` 字节）
* **涉事软件与样本**：样本文件 `5vyvx4z1.mhq.ps1` · 恶意家族 `Kimsuky (Emerald Sleet)` · 排查目标进程 `vmxnet`、`vmsrvc`、`vmtoolsd`、`vmwaretray`、`vboxservice`、`vboxtray`、`idaq`、`idaq64`、`autoruns`、`dumpcap` · 伪装特征 `Chrome/Edge 141`（`Edge 141.0.0.0`）User-Agent、C2 路径 `logs/<随机ID>`（含 ROT13 标记 `ORTVA` -> `BEGIN`） · SHA-256：`e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_e54f95f0bc43_e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_e54f95f0bc433c97.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游鱼叉载体触发与脚本启动

* **行为序列与强迫交互**：
  1. 本样本为 `40,404` 字节的二阶段 PowerShell 侦察与控制脚本 `5vyvx4z1.mhq.ps1`，由前置 `.lnk` 或 `.chm` 鱼叉载体落地后静默拉起。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：分析环境与虚拟化进程探测（反沙箱）

* **行为序列与强迫交互**：
  1. 脚本开头调用函数 `vd`，通过混合明文、凯撒移位与格式化切片字符串排查当前运行进程。
  2. 检查名单覆盖 VMware、VirtualBox 服务/驱动及 IDA Pro、Sysinternals 等分析工具（如 `vmxnet`、`vmsrvc`、`vmtoolsd`、`vmwaretray`、`vboxservice`、`vboxtray`、`idaq`、`idaq64`、`autoruns`、`dumpcap`），若命中分析环境则退出执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：伪装浏览器通信与指令交互

* **行为序列与强迫交互**：
  1. 通过反沙箱校验后，脚本利用 `WebSession` 伪造 `Chrome/Edge 141` User-Agent 发起 HTTP 请求。
  2. 访问远端 `logs/` 路径端点并提交经移位 `13` 解码为 `BEGIN` 的初始标识，随后进入指令拉取循环（具体 C2 域名未在静态文本层直接明文呈现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **多态凯撒移位与日更指纹**：脚本内使用逐字符移位循环（偏移量 `+10` 与 `+13`，例如将 `ORTVA` 解码为 `BEGIN`）配合 `'{0}{1}{2}{3}' -f 'vm','sr','v','c'` 格式拼接隐藏进程名；对比前一日同源样本（移位 `+19`/`+22`），表明后台生成器会动态轮换移位密钥与标识符。
* **静态可观测内容**：全文件 `40,404` 字节为明文脚本，静态文本直接暴露反 VM/逆向工具排查列表、伪造浏览器 UA 与 `logs/` 会话标记。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为本地独立捕获实样静态归档，无外部网页报告链接）。
* **真实下载样本**：
  * MalwareBazaar 样本归档：https://bazaar.abuse.ch/sample/e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690/
  * SHA-256：`e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690`
  * 本地样本总库路径：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Kimsuky_(Emerald_Sleet)_e54f95f0bc43_e54f95f0bc433c97026d8dcbabbf25181ac9199581f6f6365594243e2b182690.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Kimsuky_(Emerald_Sleet)_e54f95f0bc433c97.ps1`
