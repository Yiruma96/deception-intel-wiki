# [事件] ESET披露TZRat安卓银行远控木马（2026-12）：滥用无线ADB配对scrcpy隐蔽投屏与无障碍控屏及MediaProjection回退链

- **追踪批次**：`Hop-159A`
- **涉及地区**：欧洲/中东（罗马尼亚、阿联酋）
- **披露/更新时间**：2026-12
- **§0 准入自检**：ESET 2026-12-01一手研究报告披露2026年9月新现身的高危金融安卓木马TZRat，通过非Play侧载诱导开启无线调试（ADB）配对合法scrcpy静默镜像屏幕，结合无障碍服务执行超百条UI远控指令，并在无线调试配对失败时自动回退至应用层MediaProjection投屏，完整覆盖A1+A2+A6复合权限诱导链。

## 1. 机制与诱骗面综述

依据ESET 2026年12月1日发布的《Silent takeover: New Android malware secretly streams screens》研究报告：TZRat是2026年9月起活跃于罗马尼亚与阿联酋的新型财务动机Android远控木马（从未上架Google Play）。其核心创新在于“双通道隐蔽录屏+无障碍精细操控”架构：在通过社工诱导受害者侧载安装后，TZRat首先诱导开启开发者选项与无线调试（Wireless ADB）并完成本地配对，进而拉起合法的`scrcpy`工具（支持Android 14+，弥补老旧`minicap`失效短板）以纯镜像模式向C2静默回传受害者屏幕画面，同时利用无障碍服务（Accessibility Services）执行超过100条UI导航与点击指令；若无线ADB配对失败，TZRat立即自动降级调用应用层`MediaProjection`截屏流作为备选方案，确保在任何Android版本上均能完成无声金融接管。

## 2. 端侧四阶段交互链

1. 攻击者通过非官方渠道分发仿冒工具/客服APK，诱导受害者开启允许未知来源并完成侧载安装与受限设置放行 → 2. TZRat启动后弹出高仿真引导页，一方面诱导用户开启无障碍服务以“激活自动辅助功能”，另一方面分步引导进入开发者选项打开无线调试并输入配对码 → 3. 无线调试配对成功后，TZRat在后台静默挂载`scrcpy`向C2持续传输实时画面；若配对受阻，则弹出系统投屏请求框切换至`MediaProjection`回退链路 → 4. 攻击者在远端实时观屏下通过无障碍服务向网银与支付App下发百余种自动化指令，窃取凭据并静默完成大额转账

## 3. 核心要点提炼

> TZRat将无线ADB+`scrcpy`镜像、无障碍百条UI指令与`MediaProjection`回退通道三合一，标志着A6屏幕共享诱导正从单一投屏弹窗向“无线调试提权+双通道保底”演进。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需重点关联“新装侧载App + 诱导进入开发者选项/无线调试配对 + 并发无障碍服务激活”的极高危异常链，在非开发人员设备上对陌生应用触发本地ADB端口连接或`scrcpy`进程拉起立即阻断；page-tagger与3B Agent应识别教唆用户开启“开发者选项/无线调试/输入六位配对码”的图文引导页并触发红色反诈拦截。

## 5. 一手验证来源

- [Silent takeover: New Android malware secretly streams screens - ESET](https://www.eset.com/blog/en/research/silent-takeover-new-android-malware-secretly-streams-screens/)
