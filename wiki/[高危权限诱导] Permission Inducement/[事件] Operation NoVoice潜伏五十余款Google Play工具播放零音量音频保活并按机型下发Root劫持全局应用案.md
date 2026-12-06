---
title: "[事件] Operation NoVoice潜伏五十余款Google Play工具播放零音量音频保活并按机型下发Root劫持全局应用案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-99A"
ui_self_check: "用户从Google Play官方商店下载看似干净无任何危险权限请求的手机清理器、拼图游戏或相册工具打开正常使用时，应用从PNG图片末尾解出隐藏插件播放零音量音频保活，并按机型匹配漏洞篡改系统核心库注入WhatsApp等全机应用。"
---

# [事件] Operation NoVoice潜伏五十余款Google Play工具播放零音量音频保活并按机型下发Root劫持全局应用案

## 0. §四.4 界面诱骗一句话自检
> 用户从Google Play官方商店下载看似干净无任何危险权限请求的手机清理器、拼图游戏或相册工具打开正常使用时，应用从PNG图片末尾解出隐藏插件播放零音量音频保活，并按机型匹配漏洞篡改系统核心库注入WhatsApp等全机应用。

## 1. 事件摘要与核心载体
McAfee移动研究团队于2026年3月揭露潜伏在Google Play官方商店50余款日常清理、益智游戏与相册美图应用中的大规模多阶段安卓Rootkit战役`Operation NoVoice`：为利用用户对官方应用市场的天然信任并规避静态权限审查，这50余款载体应用在清单中不申请任何敏感权限，且提供完全正常的前台清理或游戏界面；当用户点击打开应用后，代码静默读取自身`assets`内看似正常的PNG图片，提取追加在PNG `IEND`结束标记之后的加密载荷内存加载，播放名为`R.raw.novioce`的零音量静音音轨防止被Android后台冻结，同时采集30余项硬件与补丁指纹上报C2按机型精准投递本地提权代码覆写Android核心系统库——使此后用户打开的包括WhatsApp在内的每一个联网应用均自动注入窃密插件，且恢复出厂设置亦无法清除。

## 2. 端侧交互行为链（4 阶段）
1. 以零高危权限声明和正常可用的手机清理、拼图游戏、相册工具外观混入Google Play，诱导海量用户放心安装打开 → 2. 运行时解析包内多态PNG图像`IEND`尾部隐藏字节解密内存加载插件，循环播放零音量`novioce`静音轨道维持后台常驻 → 3. 采集内核版本与安全补丁等级等30余项指纹回传C2，针对性下发匹配该机型的本地提权模块攻破系统分区 → 4. 篡改全局共享系统基础库植入BufferA/BufferB双通道载荷，用户此后每次打开WhatsApp或网银即自动在宿主进程内窃取会话

## 3. 权威披露原话与界面诱骗信号
> McAfee Labs于2026年3月技术报告指出，Operation NoVoice通过50余款零异常权限的Google Play清理与游戏应用骗取用户信任打开运行，从PNG图像IEND标记后提取载荷并播放零音量音轨novioce保活，继而按设备指纹下发提权代码篡改系统核心库劫持WhatsApp等全机应用。

## 4. 3B Agent 端侧防御与检测要点
结合SG深度扫描应用`assets/res`图像文件`IEND`或`EOI`块后异常挂载高熵尾随数据（Polyglot Image）并拦截`DexClassLoader/InMemoryDexClassLoader`内存加载，同时由HSDR监控零音量音轨保活及系统分区库完整性告警。

## 5. 权威一手信源
- [Operation NoVoice: Android Malware Found in 50+ Google Play Apps Playing Zero-Volume Audio - McAfee](https://www.mcafee.com/blogs/internet-security/operation-novoice-android-malware-mcafee-research/)
- [Operation NoVoice Technical Breakdown: PNG IEND Polyglot & System Library Hijacking - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/new-research-operation-novoice-rootkit-malware-android/)
