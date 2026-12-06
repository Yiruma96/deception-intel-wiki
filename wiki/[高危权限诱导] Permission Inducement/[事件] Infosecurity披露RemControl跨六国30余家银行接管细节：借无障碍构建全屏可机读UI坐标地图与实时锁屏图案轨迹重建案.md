---
title: "[事件] Infosecurity披露RemControl跨六国30余家银行接管细节：借无障碍构建全屏可机读UI坐标地图与实时锁屏图案轨迹重建案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "西欧、中东与加拿大"
date: "2026-09"
hop: "Hop-112A"
ui_self_check: "受害者被诱骗授予无障碍权限后，RemControl无需高带宽录屏即可实时抽取屏幕上每个可见控件的精确坐标、文本与交互状态生成机读地图，同时全程记录锁屏九宫格图案滑动轨迹与覆盖层窃取银行卡信息。"
---

# [事件] Infosecurity披露RemControl跨六国30余家银行接管细节：借无障碍构建全屏可机读UI坐标地图与实时锁屏图案轨迹重建案

## 0. §四.4 界面诱骗一句话自检
> 受害者被诱骗授予无障碍权限后，RemControl无需高带宽录屏即可实时抽取屏幕上每个可见控件的精确坐标、文本与交互状态生成机读地图，同时全程记录锁屏九宫格图案滑动轨迹与覆盖层窃取银行卡信息。

## 1. 事件摘要与核心载体
Infosecurity Magazine 援引 Group-IB 深度调查披露了自 2026 年 7 月起横扫西欧、中东与加拿大 6 个国家、定向打击逾 **`30` 家零售银行**的新型远控木马 `RemControl` 的端侧界面接管机理。与依赖纯视频推流的传统 VNC 木马不同，`RemControl` 深度滥用安卓无障碍服务对屏幕内容实施结构化采集——实时向攻击者回传一份**涵盖当前屏幕每一个可见 UI 元素的机读地图（包含精确坐标、文本内容与可交互状态）**，使远端操作员即便在低带宽环境下也能像操作 DOM 树一样精准点击任意银行按钮；同时它在受害者打开真实银行客户端时投射完全遮盖原界面的全屏钓鱼覆盖层窃取 PIN、网银动态码与银行卡有效期，并专门捕获按键流、选择变更与**锁屏图案解锁轨迹（Pattern Lock）**配合防卸载自保护机制实现持久设备控制。

## 2. 端侧交互行为链（4 阶段）
1. **L0 跨六国零售银行定向侧载诱骗**：通过钓鱼渠道诱导西欧、中东与加拿大银行客户安装伪装实用工具或验证应用。
2. **L1 诱导开启无障碍权限并激活自保护机制**：骗取 `AccessibilityService` 授权后立即启用防卸载自保逻辑，阻挠用户进入设置清理。
3. **L2–L3 全屏机读UI坐标树提取与锁屏图案轨迹捕获**：无障碍模块持续抽取每个控件坐标、文本及交互状态发往 C2，并在系统锁屏时完整窃取九宫格解锁图案。
4. **L4 全屏银行覆盖层窃密与精准坐标远程代操作**：在真网银上铺设全遮盖假登录页盗取 PIN 与卡有效期，再凭机读 UI 地图下发精准远程点击清空账户。

## 3. 权威披露原话与界面诱骗信号
> 报道剖析指出，RemControl 通过无障碍服务将受害者手机屏幕实时转化为包含坐标、文本与交互状态的机读地图，叠加全屏银行覆盖层与锁屏图案捕获，赋予攻击者近乎外科手术级的远程控机精度。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测无障碍服务在 `onAccessibilityEvent` 中递归遍历 `AccessibilityNodeInfo` 序列化全屏控件 `boundsInScreen` 坐标树并通过 WebSocket 实时上报的远控模式。
- **page-tagger（页面打标）**：识别在零售银行客户端启动瞬间铺设全屏不透明 WebView 覆盖层要求重输 PIN、银行卡号与有效期的钓鱼界面。
- **HSDR + 3B Agent**：对后台无障碍服务持续读取系统锁屏界面（`com.android.systemui` Keyguard 节点）与全屏控件树坐标的异常行为立即熔断并告警。

## 5. 权威一手信源
- [RemControl Banking Trojan Gives Attackers Machine-Readable UI Maps, Pattern Lock Capture & Full-Screen Overlays Across 30+ Banks - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/banking-trojan-remote-control/)
