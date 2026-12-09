# [事件] Google Gemini CLI与Anthropic Claude Code终端编程智能体自动化暴露漏洞及Cloudflare智能体沙箱逃逸披露案

* **攻击类型**：终端编程 AI 智能体自动化暴露漏洞（代码执行与 API 密钥窃取）/ 云端 AI 智能体执行沙箱逃逸与跨租户数据暴露
* **活跃时间与地区**：2026 年 8 月 10 日 Check Point Research 周报通报披露（相关厂商已完成修复） · 全球使用 AI 编程助手与智能体云沙箱的研发环境
* **涉事软件与样本**：
  * **受影响客户端/平台**：`Google Gemini CLI`（漏洞编号 `CVE-2026-12537`，CVSS 评分 `10.0`）、`Anthropic Claude Code`（漏洞编号 `CVE-2026-54316`）、`Cloudflare Code Mode`（基于 `workerd` 运行时，继承 5 项漏洞，其中 2 项被 Cloudflare 评定为严重 Critical）
  * **风险能力与暴露面**：自动化编程工作流中的任意代码执行、API 密钥窃取、TypeScript 智能体运行时沙箱逃逸与跨租户数据泄露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开发者端侧与云端 AI 智能体编程环境集成

* **行为序列与强迫交互**：
  1. 开发者在本地工作站部署并运行终端编程智能体 `Google Gemini CLI` 或 `Anthropic Claude Code`，或依托云端 `Cloudflare Code Mode` 允许 AI 智能体编写 TypeScript 代码直接调用底层工具。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发智能体工作流或运行时底层边界漏洞

* **行为序列与强迫交互**：
  1. **终端 CLI 智能体侧**：安全研究人员披露 `Google Gemini CLI` 工作流存在满分高危漏洞 `CVE-2026-12537`（CVSS 10.0），`Anthropic Claude Code` 存在漏洞 `CVE-2026-54316`，均涉及智能体自动化执行环境的安全边界暴露。
  2. **云端智能体沙箱侧**：Check Point Research 演示了 `Cloudflare Code Mode` 从底层 `workerd` 运行时继承的 5 项漏洞，允许在智能体编写并执行 TypeScript 工具调用代码时突破运行时隔离。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：越权自动化执行与沙箱隔离突破

* **行为序列与强迫交互**：
  1. 在 `Google Gemini CLI` 与 `Anthropic Claude Code` 受影响版本中，漏洞可将自动化环境暴露于未经授权的代码执行风险之下，突破智能体对命令行或自动化操作的安全约束。
  2. 在 `Cloudflare Code Mode` 受影响托管环境中，继承自 `workerd` 的缺陷（其中 2 项被定级为 Critical）可被利用实现沙箱逃逸（sandbox escape）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：API 密钥窃取、跨租户数据暴露与厂商补丁处置

* **行为序列与强迫交互**：
  1. 成功利用终端编程智能体自动化暴露漏洞可导致本地环境中的 API 密钥遭到窃取以及任意代码执行；成功利用 `workerd` 沙箱逃逸漏洞则可造成跨租户数据暴露（cross-tenant data exposure）。
  2. 披露后，Google 与 Anthropic 均已为受影响 CLI 工具发布修复补丁版本；Cloudflare 对其中两项严重漏洞评级为 Critical，并完成了托管 Workers 环境的修复。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [August 2026 AI Threat Intelligence: Vulnerabilities Exposing Automation in Gemini CLI & Claude Code and AI Sandbox Escapes - Check Point Research](https://research.checkpoint.com/2026/10th-august-threat-intelligence-report)
