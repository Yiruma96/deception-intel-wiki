# [sample] macOS Flasfa 跨平台 Python 后门样本（d852ee72）

* **攻击类型**：恶意脚本投递 · 终端口令交互采集与后台持久化驻留
* **活跃时间与地区**：公开样本档案未披露具体活跃时间、目标地域、感染规模与涉案损失
* **涉事软件与样本**：伪装及载荷脚本 `Flasfa.py`（26,829 字节明文 Python 脚本，原归档 `Flasfa (FlsplyDp).zip`） · 恶意家族 `Flasfa` · 持久化服务标识 `com.apple.Update.Services` · 关联外连域名 `mac[.]update[.]zyns[.]com` · 载荷 SHA-256：`d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Flasfa_d852ee72d275_Flasfa (FlsplyDp).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Flasfa_d852ee72d27509a2.py`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本载荷投递与终端执行入口

* **行为序列与强迫交互**：
  1. 攻击者以明文 Python 源码 `Flasfa.py`（无 Mach-O 二进制签名）形式投递样本，诱导用户在命令行环境中运行脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：公共目录落盘与伪系统服务名驻留

* **行为序列与强迫交互**：
  1. 脚本向公共共享路径写入 `update.py` 与 `update.sh` 辅助组件，并注册 `LaunchAgents` 自启动项。
  2. 自启动配置借用 `com.apple.Update.Services` 这一系统更新风格名称并设置登录自动拉起，以常规系统组件名义维持长期驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：终端命令行交互式口令提示

* **行为序列与强迫交互**：
  1. 样本未构造任何图形化假密码弹窗或权限请求框，而是调用 Python 标准库 `getpass` 在命令行终端请求用户输入口令。
* **真实诱骗原话 / 界面文案**：

> **【终端命令行输入提示】**
> * `"Password for %s:"`（提示输入对应用户口令的终端字符提示）

#### 阶段 4：主机标识采集与周期性远程回连

* **行为序列与强迫交互**：
  1. 样本收集主机与平台标识后，借助内置 HTTP 与压缩通信模块按多档轮询策略与远程域名 `mac[.]update[.]zyns[.]com` 维持编码通道交互。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **纯脚本形态与命名伪装**：样本为 26,829 字节纯文本 Python 源码，天然规避传统 Mach-O 签名校验；通过在公共目录落盘并采用仿苹果系统更新风格的 `LaunchAgents` 服务标签降低异常感知。
* **核心架构与功能边界**：静态代码包含 `getpass` 终端交互、系统标识收集（`platform`、`uuid`）、本地轻量数据库（`anydbm`）以及基于标准 HTTP/Socket 与压缩库的多档位轮询通信结构，属于无图形界面伪装的命令行后门架构。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及 Telus 相关情报摘要整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · SHA-256：`d852ee72d27509a259c203e61f0487ecf791e7ef5ba315ad3ca70d64f1c27aff`
  * 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/raw_archives/Flasfa_d852ee72d275_Flasfa (FlsplyDp).zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/macOS/malicious_samples/payloads/Flasfa_d852ee72d27509a2.py`
