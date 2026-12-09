# [sample] macOS GoSorry 动态库侧载寄生与后台静默窃密样本（17b84ed0）

* **攻击类型**：动态库劫持侧载 · 静默后台信息窃取
* **活跃时间与地区**：公开样本档案未披露具体活跃时间、目标地域、感染规模与涉案损失
* **涉事软件与样本**：恶意动态库 `liboptimizer.dylib`（10,748,064 字节 Go 编译 `x86_64` 无签名 Mach-O 动态库） · 恶意家族 `GoSorry` · 档案标注外连与二阶段线索 `raw[.]githubusercontent[.]com/sorry2022/iamsorry/test/89c62c0abaed69184f7a0d779dc0dba9[.]jpg`、`ifconfig[.]me` · 载荷 SHA-256：`17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GoSorry_17b84ed0f8bd_GoSorry.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GoSorry_17b84ed0f8bdbb66.dylib`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：以通用动态库名随宿主应用投递

* **行为序列与强迫交互**：
  1. 样本不以独立桌面应用形式分发，而是以通用优化库名 `liboptimizer.dylib` 附着于被替换或木马化的宿主应用包中，利用动态库侧载机制随软件分发进入终端。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借宿主进程加载并全程无界面静默执行

* **行为序列与强迫交互**：
  1. 用户正常启动宿主应用后，恶意 `liboptimizer.dylib` 在宿主进程内自动加载执行。
  2. 执行过程不触发任何前端弹窗、假密码框或系统权限诱导界面，借助宿主正常界面背景隐蔽运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：调用数据库与安全框架读取本地敏感存储

* **行为序列与强迫交互**：
  1. 样本链接 `Security` 与 `CoreFoundation` 系统框架，并通过内嵌的 `sqlite3` 接口批量读取本地 SQLite 数据库文件；原始档案将其归纳为面向浏览器凭据、钥匙串与钱包数据的后台窃密组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：网络侦察与白域隐写载荷拉取（归档标注行为）

* **行为序列与强迫交互**：
  1. 原始样本档案标注其利用 `ifconfig[.]me` 获取公网地址并借助 GitHub Raw 托管的 JPEG 图片隐写拉取二阶段载荷及外传数据（注：该网络与隐写通道未在静态提取符号片段中直接复现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态库寄生与体积膨胀**：样本为 `10,748,064` 字节的 64 位无签名 Mach-O 动态库（无代码签名证书），采用 Go 语言静态构建并包含 18,062 个符号；通过寄生于宿主应用启动流程规避针对独立主程序的可信签名拦截。
* **能力实证与静态边界**：符号结构明确证实其具备 `sqlite3` 批量数据库解析能力与 `Security.framework` 调用接口；但局部导出符号中未直接出现网络模块明文或 GitHub Raw URL，因此白域隐写与二阶段回连属档案情报归属，仍待动态执行进一步核验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`17b84ed0f8bdbb6619d64bf686a6b990f497b378e3b70792e2cd896c2abda14d`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/GoSorry_17b84ed0f8bd_GoSorry.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/GoSorry_17b84ed0f8bdbb66.dylib`
