---
title: "[事件] 安卓设备管理员DeviceAdminReceiver生命周期实证与伪系统补丁覆盖层诱点Activate及onDisableRequested防撤销机制剖析案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2019-02"
hop: "Hop-109A"
ui_self_check: "伪装视频插件或系统安全更新弹出“Update patch installation”窗口，将其“Continue”按钮精准叠放在底层系统设备管理员“Activate（激活）”按钮正上方诱骗盲点，事后进设置撤销时又在onDisableRequested回调中阻挠取消。"
---

# [事件] 安卓设备管理员DeviceAdminReceiver生命周期实证与伪系统补丁覆盖层诱点Activate及onDisableRequested防撤销机制剖析案

## 0. §四.4 界面诱骗一句话自检
> 伪装视频插件或系统安全更新弹出“Update patch installation”窗口，将其“Continue”按钮精准叠放在底层系统设备管理员“Activate（激活）”按钮正上方诱骗盲点，事后进设置撤销时又在onDisableRequested回调中阻挠取消。

## 1. 事件摘要与核心载体
综合学术界对安卓设备管理员（`DeviceAdminReceiver`）权限生命周期与滥用特征的大规模实证测绘及 ESET 对安卓勒索木马演进的专题白皮书，完整勾勒了 `BIND_DEVICE_ADMIN` 在获取与防卸载两端的界面欺骗闭环。在获取阶段，木马除直接用安全防护话术诱骗手动激活外，还发展出精准覆盖层点击劫持（Tap-jacking）：在拉起系统原生设备管理员激活面板的同时，覆盖一层伪造“更新补丁安装（`Update patch installation`）”窗口，将假窗口的 `Continue` 按钮严丝合缝对齐在底层真系统的 `Activate` 按钮之上诱使一键激活；在防卸载阶段，木马重写 `DeviceAdminReceiver.onDisableRequested()` 回调弹出恐吓警告（如谎称取消激活将清空全部手机数据）或在旧版系统上瞬时锁屏重置 PIN 码阻断撤销操作。

## 2. 端侧交互行为链（4 阶段）
1. **L0 成人影音或系统补丁诱饵侧载**：以专属解码器或紧急安全补丁名义诱导用户下载安装声明了 `BIND_DEVICE_ADMIN` 与 `DEVICE_ADMIN_ENABLED` 的 APK。
2. **L1–L2 补丁假窗对位劫持Activate点击**：拉起系统设备管理员激活窗口，同步叠加伪装 `"Update patch installation"` 浮窗并将 `Continue` 对齐底层 `Activate` 按钮诱骗点击。
3. **L3 onDisableRequested回调恐吓与防撤销**：当受害者察觉异常进入“设置 -> 设备管理器”尝试取消勾选时，触发 `onDisableRequested()` 弹出伪造“停用将导致系统损坏/数据擦除”警告或抢先切走焦点。
4. **L4 强改锁屏PIN与全屏敲诈**：利用设备管理员 `resetPassword` / `lockNow` 能力锁死屏幕或叠加无法退出的警务罚款勒索页。

## 3. 权威披露原话与界面诱骗信号
> 实证研究表明，单看清单声明不足以刻画设备管理员滥用，恶意家族通过在激活环节将假补丁 Continue 按钮精准覆盖在系统 Activate 按钮之上，并在撤销环节滥用 onDisableRequested 回调干扰用户决策，构建了高顽固度的驻留闭环。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：联合分析 `DeviceAdminReceiver` 子类中 `onDisableRequested()` 的异常长文本恐吓字符串、`lockNow()` 调用以及与悬浮窗绘制代码的耦合。
- **page-tagger（页面打标）**：检测系统 `DeviceAdminAdd` 活动处于前台栈顶时任何第三方视图叠加或诱导点击固定坐标区域的伪补丁界面。
- **HSDR + 3B Agent**：在 `DeviceAdminAdd` 界面强制开启遮挡触摸过滤，并对非企业 MDM 签名的消费类应用申请设备管理员给出最高级别锁机防卸载风险提示。

## 5. 权威一手信源
- [Device Administrator Use and Abuse in Android: Lifecycle, onDisableRequested & Detection Characterization - ResearchGate](https://www.researchgate.net/publication/336456839_Device_Administrator_Use_and_Abuse_in_Android_Detection_and_Characterization)
- [Trends in Android Ransomware: Covert Tap-Jacking 'Update Patch Installation' Over Device Admin Activate Button - ESET White Paper](https://web-assets.esetstatic.com/wls/de/dokumente/white-papers/ESET_Trends_2017_in_Android_Ransomware.pdf)
