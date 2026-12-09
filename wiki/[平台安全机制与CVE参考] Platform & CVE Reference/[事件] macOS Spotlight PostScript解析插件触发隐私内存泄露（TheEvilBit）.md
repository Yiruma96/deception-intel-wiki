# [事件] macOS Spotlight PostScript解析插件触发隐私内存泄露（TheEvilBit）

* **攻击类型**：内存安全缺陷 / 后台文档解析器信息泄露
* **活跃时间与地区**：2026-08-17（TheEvilBit / Iru 研究团队公开披露）· 全球 macOS 终端
* **涉事软件与样本**：macOS Spotlight PostScript 解析插件（同时提及 Spotlight 与 QuickLook 插件解析面；当前引言语料未披露特定 CVE 编号与具体样本哈希，完整技术细节见原文指向的 Iru 博客）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：特制 PostScript 文件落盘

* **行为序列与强迫交互**：
  1. 单个畸形构造的 PostScript 文件到达目标 macOS 终端。
  2. 攻击面利用系统索引插件需处理多样化非标准文档格式的特性，不依赖受害者运行可执行安装程序。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Spotlight 插件后台解析触发内存缺陷

* **行为序列与强迫交互**：
  1. 系统后台 Spotlight 自动调用内置 PostScript 插件对该文件执行元数据索引与解析。
  2. 解析器在处理畸形结构时触发内存破坏与边界处理缺陷（研究人员通过审计该插件反编译解析函数发现）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统内存隐私泄露

* **行为序列与强迫交互**：
  1. 单份畸形 PostScript 文件即可在极低交互门槛下引发 Mac 内存数据泄露，绕过常规面向可执行文件的安全拦截与隐私弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [TheEvilBit (2026-08-17) — How a Single PostScript File Leaks Your Mac's Memory](https://theevilbit.github.io/posts/how-a-single-postscript-file-leaks-your-macs-memory)
  * [Iru Blog — How a Single PostScript File Leaks Your Mac's Memory](https://www.iru.com/blog/how-a-single-postscript-file-leaks-your-macs-memory)
