---
title: "Web 2025-03 含真实矢量路径掩护的 onload + hexToString 解码跳转 SVG 钓鱼实样（d7c17b9e）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "SVG-Onload-HexRedirect-Phish"
sha256: d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb
first_seen: "2025-03-12"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\d7c17b9e274b724a\\d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip"
attack_surface: ["SVG-onload redirector", "hex-encoded URL", "vector-path camouflage"]
coercion_mechanisms: ["silent browser auto-redirect"]
evasion_techniques: ["SVG onload event trigger", "hex-to-string URL obfuscation", "visible bezier path camouflage"]
solvable_layers: ["SG", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Web 2025-03 含真实矢量路径掩护的 onload + hexToString 解码跳转 SVG 钓鱼实样（d7c17b9e）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb` |
| **原始交付文件名 / 归档** | `d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg` |
| **归属家族 / 赛道** | `SVG-Onload-HexRedirect-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2025-03-12`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,442` 字节 |
| **本地落盘路径（永久留存）** | [d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d7c17b9e274b724a/d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg) |
| **本地归档路径** | [d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.zip) |
| **父级事件档案** | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 核心发现摘要

2025-03-12 捕获的 1,442 字节高隐蔽跳转型钓鱼 SVG（`d7c17b9e`）。区别于零图形节点的空壳 SVG，本样本包含完整贝塞尔曲线 `<path d="m 2015.26,0 c 1112.97,..." style="fill:#fff">` 模拟真实矢量图标外形以规避“无矢量节点”静态启发规则，同时在根标签绑定 `onload="redirectToLink()"`，借 `hexToString()` 在运行时将十六进制密文实时还原为钓鱼 URL 并自动跳转。

## 3. 逆向与静态结构实证

- 根标签 `onload` + 十六进制隐藏 URL：`onload="redirectToLink()"` 搭配 `hex.match(/.{1,2}/g).map(byte => String.fromCharCode(parseInt(byte, 16))).join('')`，源码中零明文 `http`/`https` 字符串。
- 白色隐形矢量曲线垫片：`<path ... style="fill:#fff">` 在白底上视觉不可见却能骗过仅统计 `<path>` 存在性的粗粒度过滤。

## 4. 完整诱导与攻击链还原

以业务附件发送 `.svg` -> 浏览器打开瞬间触发根元素 `onload` -> `hexToString` 解码目标钓鱼页地址并零点击跳转至凭证收割门户。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-SVG-Phishing-Smuggling`, `Web-Onload-AutoRedirect`
- **诱导心理机制**：`silent-browser-auto-redirect-to-phish`
- **对抗逃逸特征**：`svg-root-onload-event-trigger`, `hex-to-string-url-hiding`, `real-bezier-vector-path-camouflage`
- **分层落地判定**：`SG` 对任何 `.svg` 根元素含 `onload=` 事件属性且内嵌 `parseInt(..., 16)`/`String.fromCharCode` 动态解码脚本直接 100% 判黑；`page-tagger` 与 `3B-Agent` 追踪跳转落地页拦截密码框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, 3B-Agent` — 样本为 1,442 字节纯明文 SVG（魔数 3c3f786d6c207665 即 XML 头），无加密、无加壳、无压缩，SG 可直接读取 onload 事件、hexToString 脚本与十六进制串，静态层完全可解，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d7c17b9e274b724a/d7c17b9e274b724ad1a8c385173b0beba9ba0b3132e7b4aa47d7b8a31698d2bb.svg)

**实证复核摘要**：该样本为 1,442 字节明文 SVG，根元素挂载 onload 事件调用 redirectToLink()，以自定义 hexToString() 将十六进制串还原为跳转 URL，解码后域名指向 yuv[.]soundeslink[.]com，并含真实贝塞尔矢量路径作为可见掩护。文件未加密未压缩，字节层面完全可静态分析，行为上属于一次静默浏览器跳转，符合凭证钓鱼链前端走私组件特征。需诚实界定：SVG 内无任何密码框、表单或 UI 诱骗元素（ground_truth 中 has_pwd_input 为 false），凭证采集发生在远端落地页，而落地页字节不在本地样本内，无法在本样本上直接验证。页面打标模型对该无文本 SVG 缺乏可判读特征，实际可解层应为 SG 正则检测与 3B-Agent 对脚本语义及十六进制解码的理解，原报告的 page-tagger 层属于超出样本证据的声明。

**本地磁盘实测证据锚点**：
- 实测 1,442 字节，SHA-256 与文件名及原报告一致；魔数 3c3f786d6c207665 对应明文 XML 声明，确认为未加密未压缩的纯文本 SVG。
- 根元素挂载 onload 事件调用 redirectToLink()，hexToString() 通过 parseInt(byte,16) 与 String.fromCharCode 还原十六进制串；hexUrl 以 68747470733a2f2f 开头（解码为 hxxps://），完整解码指向 hxxps://yuv[.]soundeslink[.]com/ce/c/67c5e7f4c595933e3a3810a6/67ca30ce367f077bad430...（ground_truth 文本头在路径处截断）。
- 文件含真实贝塞尔曲线路径（d 属性以 m 2015.26,0 c 1112.97,0 2015.25,389.41 2015.25,869.75 开头），提供可见图形掩护，规避空壳 SVG 特征。

**自查纠偏记录（较旧版报告修正项）**：
- 自动化标记 E7-SG-OVERCLAIM-ENCRYPTED-OR-PACKED 不成立：实测为 1,442 字节明文 XML/SVG，无加密无加壳，全文可读，不存在 SG 过度声明。
- ground_truth 的 urls 字段为空，因落地 URL 仅以十六进制形式存在、未解码则无明文 IOC；原 MD 摘录未见解码后的实际域名，证据区需补充解码结果。
- 原 MD 将 page-tagger 列为可解层，但该 SVG 无可见文本、表单或 UI 块，页面打标模型在样本自身字节上缺乏可判读特征，且落地页内容未落盘，该层声明缺乏依据。
<!-- CLAUDE_AUDIT_END -->
