---
title: "[事件] 卡巴斯基经典剖析Backdoor.AndroidOS.Obad.a：畸形AndroidManifest.xml漏洞夺取扩展设备管理员权限却从系统管理员列表彻底隐身案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄罗斯与全球"
date: "2013-06"
hop: "Hop-113A"
ui_self_check: "受害者误装短信或恶意站点投递的APK并误点激活后，Obad.a利用安卓系统解析畸形AndroidManifest.xml的缺陷获得扩展设备管理员权限，但在“系统设置 -> 设备管理器”列表中却完全隐身不可见，导致受害者无法撤销卸载。"
---

# [事件] 卡巴斯基经典剖析Backdoor.AndroidOS.Obad.a：畸形AndroidManifest.xml漏洞夺取扩展设备管理员权限却从系统管理员列表彻底隐身案

## 0. §四.4 界面诱骗一句话自检
> 受害者误装短信或恶意站点投递的APK并误点激活后，Obad.a利用安卓系统解析畸形AndroidManifest.xml的缺陷获得扩展设备管理员权限，但在“系统设置 -> 设备管理器”列表中却完全隐身不可见，导致受害者无法撤销卸载。

## 1. 事件摘要与核心载体
Kaspersky Securelist 发布的里程碑式逆向报告，剖析了当时被誉为“最复杂安卓木马”的 **`Backdoor.AndroidOS.Obad.a`** 如何将界面防撤销与系统级漏洞结合。该木马不仅利用 `DEX2JAR` 解析缺陷对抗逆向分析、通过修改非标 `AndroidManifest.xml` 干扰动态沙箱，更核心的是利用了一项未公开的安卓操作系统漏洞：**在获取扩展设备管理员（Extended Device Administrator）权限后，成功使自身从系统“设备管理器”应用列表中彻底消失**，导致普通用户即便发现手机异常扣费也根本找不到取消管理员激活的开关，从而彻底锁死卸载通道；驻留期间，木马通过 USSD 静默查询话费余额、向高价增值号码群发短信并自动删除回执、充当远程代理（Proxy）与远控 Shell，甚至在检测到蓝牙开启时主动向附近手机扫描推送恶意安装包横向传播。

## 2. 端侧交互行为链（4 阶段）
1. **L0 恶意下载与蓝牙近场扫描投递**：经钓鱼链接、免费 Wi-Fi 劫持或已感染设备的蓝牙自动扫描推送，诱导目标安装畸形封装的 `Obad.a` APK。
2. **L1 激活扩展设备管理员并触发列表隐身漏洞**：骗取管理员权限后，利用安卓清单解析漏洞使自身脱离“设置 -> 设备管理器”可见清单，让受害者无处撤权。
3. **L3 USSD查余额、暗发高价扣费短信与删除回执**：接收 C2 指令通过 USSD 摸底手机话费余额，向收费短号发短信并瞬间删去运营商扣费回复。
4. **L4 远程Shell、代理转发与蓝牙横向裂变**：开放控制台远控与流量代理通道，并持续搜索周边开启蓝牙的手机复制扩散。

## 3. 权威披露原话与界面诱骗信号
> 卡巴斯基深度逆向揭示，Obad.a 通过畸形 AndroidManifest.xml 漏洞实现了“持有设备管理员特权却在系统管理员列表中彻底隐身”的反卸载死局，奠定了安卓高危权限对抗的技术演进基线。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在 APK 静态解析引擎中加固对非标准畸形 `AndroidManifest.xml` 结构、`DeviceAdminReceiver` 异常元数据声明及隐蔽 USSD 扣费指令的容错查杀。
- **HSDR（高敏行为识别）**：直接对比底层 `DevicePolicyManager.getActiveAdmins()` 活跃列表与系统设置 UI 渲染列表的一致性，阻断任何隐藏管理员条目的畸形包激活。
- **3B Agent**：对老旧未补丁安卓终端启用异常增值短信拦截与蓝牙未知文件接收禁用策略。

## 5. 权威一手信源
- [The Most Sophisticated Android Trojan (Backdoor.AndroidOS.Obad.a): Hidden Device Administrator Privilege Exploit, USSD & Proxy - Kaspersky Securelist](https://securelist.com/the-most-sophisticated-android-trojan/35929/)
