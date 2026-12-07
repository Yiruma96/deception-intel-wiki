# [事件] Zimperium披露GoldPickaxe回归版生物特征窃密木马（2026-07）：无障碍JSON抓屏、MediaProjection直播与伪造刷脸循环录播人脸视频

- **追踪批次**：`Hop-161A`
- **涉及地区**：亚太/全球
- **披露/更新时间**：2026-07
- **§0 准入自检**：Zimperium zLabs 2026-07-09深度报告披露GoldPickaxe生物特征窃密木马新变种：通过<enhance_display_true>指令借无障碍服务以JSON格式实时抓屏、通过<screen_share_true>指令滥用原生MediaProjection开启实时投屏，并以<face_video_judu>/<face_video_accept>伪造刷脸失败/成功循环劫持摄像头录制人脸活体视频（A1+A6+生物诱骗）。

## 1. 机制与诱骗面综述

依据Zimperium zLabs 2026年7月9日发布的《GoldPickaxe Returns: When Your Biometric Information is as Important as Your Money》技术报告：曾开创“窃取人脸用于AI换脸绕过银行刷脸认证”先河的GoldPickaxe家族于2026年夏季携全面升级的C2指令集回归。该变种同时整合三大高危端侧采集链路：（1）响应`<enhance_display_true>`指令，滥用Android无障碍服务实时抓取前台UI元素树并以JSON格式持续回传C2；（2）响应`<screen_share_true>`指令，调用原生`MediaProjection` API开启不受限实时屏幕共享；（3）响应`<face_video_judu>`与`<face_video_accept>`指令，在App内伪造高仿真“人脸识别未通过请重试 / 请摇头眨眼重新验证”循环界面，诱骗受害者在镜头前反复做出活体动作并暗中录制高清人脸视频，用于后续AI换脸接管银行与数字身份账户。

## 2. 端侧四阶段交互链

1. 受害者点击钓鱼链接被引导侧载安装伪装政务或金融应用的GoldPickaxe新变种 → 2. 应用启动后连环诱导开启无障碍服务、相机权限与`MediaProjection`屏幕共享同意框 → 3. 远端C2下发`<enhance_display_true>`与`<screen_share_true>`指令，同步接收JSON界面树与实时投屏画面 → 4. C2下发`<face_video_judu>`/`<face_video_accept>`触发伪造“人脸活体核验失败请重试”循环，诱骗受害者配合完成多角度人脸视频录制并打包回传，随后用于AI换脸突破银行刷脸防线

## 3. 核心要点提炼

> GoldPickaxe 2026回归版将无障碍JSON抓屏、`MediaProjection`直播与“故意失败的假刷脸循环”三联绑定，直接针对现代银行e-KYC与人脸活体风控实施降维打击。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需对同时持有无障碍服务、`MediaProjection`与摄像头权限的非官方侧载应用触发最高级别风控，尤其阻断其在非系统相机/官方银行进程中录制人脸视频并后台外传的行为；page-tagger与3B Agent应识别仿冒政务/金融App内的“人脸验证失败请反复摇头眨眼重试”异常循环弹窗并即时告警。

## 5. 一手验证来源

- [GoldPickaxe Returns: When Your Biometric Information is as Important as Your Money - Zimperium](https://zimperium.com/blog/goldpickaxe-returns-when-your-biometric-information-is-as-important-as-your-money)
