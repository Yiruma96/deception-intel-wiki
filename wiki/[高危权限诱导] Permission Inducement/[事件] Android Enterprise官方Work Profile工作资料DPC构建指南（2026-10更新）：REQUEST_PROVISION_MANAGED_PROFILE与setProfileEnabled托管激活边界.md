# [事件] Android Enterprise官方Work Profile工作资料DPC构建指南（2026-10更新）：REQUEST_PROVISION_MANAGED_PROFILE与setProfileEnabled托管激活边界

- **追踪批次**：`Hop-159A`
- **涉及地区**：全球
- **披露/更新时间**：2026-10
- **§0 准入自检**：Android Enterprise官方文档Build a device policy controller（2026-10-23更新）详述了DPC通过REQUEST_PROVISION_MANAGED_PROFILE创建加密工作资料、经DeviceAdminReceiver.onProfileProvisioningComplete()回调并调用DevicePolicyManager.setProfileEnabled()激活的全链路，直接对应黑产以“远程入职/双开沙盒”诱导个人用户创建受控工作资料的A3变体诱骗。

## 1. 机制与诱骗面综述

依据Android Enterprise官方《Build a device policy controller》规范（2026-10-23更新）：个人设备上的工作资料（Work Profile）由DPC应用通过发起`REQUEST_PROVISION_MANAGED_PROFILE`意图引导用户创建，配置完成后系统回调`DeviceAdminReceiver.onProfileProvisioningComplete()`，允许DPC调用`enableSystemApp()`、`addAccount()`与`setProfileEnabled()`正式激活隔离的企业空间并由Profile Owner统一施加应用限制、策略与证书管理。在野“假企业招聘入职”“假金融双开安全空间”诈骗中，攻击者诱导受害者下载自研恶意DPC并完成工作资料配置，谎称“工作空间独立加密绝对安全，请在带公文包角标的银行/通讯软件内操作”，实则借Profile Owner身份完全监控工作资料内的应用安装、网络代理与企业证书。

## 2. 端侧四阶段交互链

1. 骗子以“高薪居家客服/合规金融专用工作空间”为由，引导受害者安装伪装为企业办公助手的恶意DPC应用 → 2. 应用发起`REQUEST_PROVISION_MANAGED_PROFILE`拉起系统工作资料创建向导，并配合话术“点同意创建专属加密工作区，不会影响个人数据” → 3. 工作资料激活后（`setProfileEnabled`），恶意DPC在工作空间内静默配置恶意代理/证书或推送仿冒业务App → 4. 受害者按指引在受控工作空间内登录账号或提交敏感资料，全流程暴露在攻击者Profile Owner监管之下

## 3. 核心要点提炼

> 诱导个人用户通过`REQUEST_PROVISION_MANAGED_PROFILE`创建由陌生DPC掌控的工作资料，是绕过整机Device Owner高门槛、在个人手机内开辟受控“黑盒诱骗空间”的新型A3手法。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态检测中标识非已知EMM厂商签名却声明`DeviceAdminReceiver`与`REQUEST_PROVISION_MANAGED_PROFILE`的APK；HSDR与3B Agent需在个人设备唤起工作资料配置向导时校验DPC包名信誉与企业域名归属，拦截假招聘/假金融安全空间话术诱导。

## 5. 一手验证来源

- [Build a device policy controller | Android Enterprise](https://developer.android.com/work/dpc/build-dpc)
