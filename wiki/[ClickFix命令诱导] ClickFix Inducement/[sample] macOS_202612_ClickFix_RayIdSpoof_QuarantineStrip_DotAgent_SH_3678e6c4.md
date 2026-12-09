# [sample] macOS 2026-12 伪造 Ray-ID 参数剥离隔离属性并后台驻留隐藏点文件脚本实样（3678e6c4）

* **攻击类型**：macOS ClickFix 终端粘贴命令诱导 · Gatekeeper 隔离属性剥离与隐藏点文件后台驻留
* **活跃时间与地区**：首次捕获日期 `2026-12-06`（来源：`live_malwarebazaar` 在野单包样本）· 面向 macOS 终端用户；原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：恶意家族 `macOS-ClickFix-AgentLoader`；原始样本名 `c`（`.sh` 格式，`272` 字节纯明文 Bash 脚本，文件头魔数 `0x23212f62`）；伪装追踪参数与远端投递地址（已去活）`hxxps://ld-me[.]sbs/c/b?ray-id=hqvgcql3f7m0yz`；本地暂存与隐藏落盘路径 `/tmp/.agent.<PID>` 与 `/tmp/.agent`；SHA-256 `3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb`（本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/macOS-ClickFix-AgentLoader_3678e6c4d433_3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/macOS-ClickFix-AgentLoader_3678e6c4d4334e04.sh`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：上游假安全验证页诱导终端粘贴执行

* **行为序列与强迫交互**：
  1. 按归档脉络，攻击者通过上游假 Cloudflare 或安全校验网页向 macOS 用户的剪贴板注入命令引导文本，驱使受害者主动打开 `Terminal.app` 粘贴并回车执行，从而在用户主动让渡终端信任的条件下拉起当前 `272` 字节脚本 `c.sh`。
  2. 本单包实样为终端侧落地的 Shell 加载器本体，不包含浏览器前端诱饵 HTML 与界面交互文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（前端诱骗界面未包含于本 `272` 字节脚本实体内，脚本内仅存在仿冒追踪参数 `?ray-id=hqvgcql3f7m0yz`）。

#### 阶段 2：伪造追踪参数静默拉取二阶段可执行体

* **行为序列与强迫交互**：
  1. 脚本声明严格失败退出模式后，强制定向 IPv4 链路向 `hxxps://ld-me[.]sbs/c/b?ray-id=hqvgcql3f7m0yz` 发起静默 HTTPS 下载请求。
  2. 下载得到的二阶段二进制文件首先写入带当前进程号后缀的临时暂存路径 `/tmp/.agent.<PID>`，随后赋予可执行权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程静默下载，无标准输出回显）。

#### 阶段 3：剥离 Gatekeeper 隔离属性与原子重命名隐藏

* **行为序列与强迫交互**：
  1. 为绕过 macOS 系统对未签名或未公证外部下载可执行体的拦截，脚本调用扩展属性管理工具清除暂存文件上的 `com.apple.quarantine` 隔离属性，并以容错分支抑制潜在报错。
  2. 随后脚本执行原子覆盖重命名操作，将带进程号后缀的暂存文件正式迁移为位于 `/tmp` 目录下的隐藏点文件 `/tmp/.agent`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：脱离终端后台驻留与二阶段边界

* **行为序列与强迫交互**：
  1. 脚本利用脱离挂断信号的后台拉起机制启动 `/tmp/.agent` 并将标准输出与错误流全部重定向丢弃，使二阶段载荷在用户关闭终端窗口后仍持续驻留。
  2. 注：远端 `/tmp/.agent` 对应二阶段二进制文件未落入本单包样本内，其后续具体窃密或远控行为不在当前静态字节取证范围内。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **流量标识伪装与分阶段原子落盘**：脚本在下载 URL 查询串中构造 `?ray-id=` 标识参数以仿冒常见 CDN 安全校验请求特征；文件落盘过程采用先写进程号后缀暂存文件再覆盖重命名为 `/tmp` 隐藏点文件的模式，减小下载未完成阶段触发文件完整性监测的竞态窗口。
* **Gatekeeper 绕过与脱离终端驻留**：核心对抗机制集中于下载后立即清除 `com.apple.quarantine` 扩展属性并赋予执行权，继而通过脱离终端会话控制的后台进程拉起隐藏点文件；整个过程无需额外提权弹窗，完全依托用户粘贴命令后继承的终端上下文权限运行。
* **防御缓解要点**：终端防护应重点识别从交互式终端会话派生、对 `/tmp` 隐藏路径文件连续执行扩展属性剥离、权限变更及脱离挂断后台启动的行为链，并阻断 `ld-me[.]sbs` 相关外联请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本篇为基于 MalwareBazaar 在野单包实样 `c` 的静态逆向重构档案；已按 ClickFix 剪贴板终端命令诱导归类，关联同平台背景可参见 [假验证页识别 macOS 诱导终端粘贴命令投递 MacSync 与 AMOS](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/wiki/%5BClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC%5D%20ClickFix%20Inducement/%5B%E4%BA%8B%E4%BB%B6%5D%20%E5%81%87%E9%AA%8C%E8%AF%81%E9%A1%B5%E8%AF%86%E5%88%ABmacOS%E8%AF%B1%E5%AF%BC%E7%BB%88%E7%AB%AF%E7%B2%98%E8%B4%B4%E5%91%BD%E4%BB%A4%E6%8A%95%E9%80%92MacSync%E4%B8%8EAMOS.md)）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb`）：[bazaar.abuse.ch/sample/3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb/](https://bazaar.abuse.ch/sample/3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb/)
  * 样本总库归档（原始加密归档）：[macOS-ClickFix-AgentLoader_3678e6c4d433_3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/macOS/malicious_samples/raw_archives/macOS-ClickFix-AgentLoader_3678e6c4d433_3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/raw_archives/macOS-ClickFix-AgentLoader_3678e6c4d433_3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip`）
  * 样本总库归档（解包载荷）：[macOS-ClickFix-AgentLoader_3678e6c4d4334e04.sh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E6%A0%B7%E6%9C%AC%E6%80%BB%E5%BA%93_All_Samples/04_ClickFix%E5%91%BD%E4%BB%A4%E8%AF%B1%E5%AF%BC_ClickFix/macOS/malicious_samples/payloads/macOS-ClickFix-AgentLoader_3678e6c4d4334e04.sh)（`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/macOS/malicious_samples/payloads/macOS-ClickFix-AgentLoader_3678e6c4d4334e04.sh`）
  * 调研语料本地路径：[3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.sh](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3678e6c4d4334e04/3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.sh) / [3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3678e6c4d4334e04c03dcbba98603599afc23d6580ba4a72008aa2015bb10acb.zip)
