# [事件] Android EngageSDK推送组件Intent重定向波及五千万装机（Oversecured）

* **攻击类型**：供应链 SDK 权限边界突破 · 第三方推送 SDK 导出组件缺失来源校验致同机低权限恶意应用发起 Intent 重定向（Intent Redirection）越权窃密
* **活跃时间与地区**：2025-11-03（EngageSDK `5.2.1` 发布修复）→ 2026-04-09（Microsoft 安全研究人员发布漏洞公告）→ 2026-06-01（Oversecured 发布深度复盘分析）· 全球（Google Play 生态）· 波及集成旧版 SDK 的 Android 应用**超过 5,000 万次总安装量**，其中包含**超过 3,000 万次第三方加密货币钱包应用安装量**；微软尚未报告野外部署利用，但已完整验证攻击路径，受影响应用一度被 Google Play 下架处理
* **涉事软件与样本**：涉事供应链组件为 **EngageLab EngageSDK**（推送通知 SDK，受影响版本 `< 5.2.1`，修复版本为 `5.2.1`），暴露的脆弱导出组件为 **`MTCommonActivity`**；文中亦引用同类供应链 Intent/URI 重定向实例——开源图片裁剪库 **`canhub` Image Cropper SDK**（涉及组件 `com.canhub.cropper.CropImageActivity` 与 `BitmapUtils.writeBitmapToUri`，由 Oversecured 研究员于 2024 年在某大型加密货币应用中发现）；文中列举的 2024–2026 关联移动 SDK 供应链事件还包括 `SparkCat` 窃密 SDK（2025-02，Google Play 24.2 万+下载及 App Store）、`CocoaPods` 供应链缺陷（2024-10，`CVE-2024-38366`）及 `MavenGate` 依赖劫持（2024-01，向 Google/Meta/Signal/Amazon 等 200+ 机构披露）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：供应链 SDK 盲区与漏洞随宿主应用广泛分发

* **行为序列与强迫交互**：
  1. 移动应用开发者（含大量第三方加密货币钱包及商业 App）为节省开发周期，将第三方推送通知库 EngageLab `EngageSDK`（`< 5.2.1`）以编译态二进制依赖（`.aar` / `.jar`）形式集成至自家应用中。
  2. 被集成的第三方 SDK 在宿主应用同一进程内运行，直接继承宿主应用的完整信任边界——共享同一 UID、文件系统访问权、网络权限以及密钥/凭据材料；同时第三方代码在现代移动应用中的体积与攻击面占比远高于第一方业务代码。
  3. 尽管 EngageLab 已于 2025 年 11 月 3 日在 `5.2.1` 版本中修复漏洞，但由于源码级 SAST 工具仅扫描开发者自有代码仓库、无法透视编译后的第三方二进制依赖，且团队缺乏准确的移动 SBOM 与组件版本追踪，大量装机超 5,000 万（含 3,000 万+加密钱包）的宿主应用连续数月携带该漏洞上线分发。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：典型移动应用代码与攻击面构成示意图（第一方业务代码仅占小部分，第三方 SDK 构成主要代码体量与攻击面）](../../assets/report_screenshots/p1_perm/oversecured-com-82d9fc3de4_0e51d797.png)

#### 阶段 2：同机低权限恶意应用落地与宿主目标探测

* **行为序列与强迫交互**：
  1. 同一台 Android 设备上安装了另一款恶意应用，该应用自身不索取任何与目标钱包或敏感存储相关的高危权限，借此规避用户对权限弹窗的警惕。
  2. 恶意应用扫描并识别同机已安装、且内部集成旧版 `EngageSDK`（`< 5.2.1`）的第三方加密货币钱包或商业应用。
  3. 由于旧版 `EngageSDK` 在宿主清单中导出了推送相关组件 `MTCommonActivity`（允许外部应用直接发送 Intent 启动或投递消息），该入口成为同机低权限应用跨越应用沙箱的跨进程跳板。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：源码级 SAST 与编译产物反编译分析能力对比图（传统源码 SAST 无法识别已编译第三方推送/支付/认证 SDK 中的导出组件漏洞）](../../assets/report_screenshots/p1_perm/oversecured-com-82d9fc3de4_66e03a2f.png)

#### 阶段 3：伪造内部 Intent 投递与权限重定向

* **行为序列与强迫交互**：
  1. 恶意应用构造包含恶意负载的外部 Intent，直接投递至目标宿主应用内导出的 `EngageSDK` 组件 `MTCommonActivity`。
  2. `MTCommonActivity` 在处理入站 Intent 时未验证调用方来源（Origin），也未对 Intent 参数与转发目标进行净化校验，直接将该外部 Intent 误信为宿主内部可信意图并予以重定向执行。
  3. 在无任何新增系统授权弹窗提示用户的情况下，恶意应用借此触发并获取了原本仅限宿主应用内部或受保护 `ContentProvider` 才可访问的授予权限（Content-provider permissions），成功突破 Android 沙箱隔离边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（攻击全程通过本地跨进程 Intent 静默完成，不向用户展示授权界面）。

#### 阶段 4：越权读取私有存储、令牌与加密钱包凭据

* **行为序列与强迫交互**：
  1. 获取目标宿主应用内部 `ContentProvider` 访问能力后，同机低权限恶意应用以宿主加密钱包的受信任上下文访问其私有应用目录。
  2. 攻击者可静默外泄目标应用的私有数据、会话与认证令牌（Authentication tokens），以及加密货币钱包的敏感凭据信息。
  3. 同类 SDK 导出组件与未校验 URI 缺陷在真实生态中亦表现为向 `CropImageActivity` 等导出组件传入指向宿主私有目录（如 `shared_prefs/SecureStore.xml`）的 `file://` URI，实现跨沙箱任意覆盖或窃取凭据文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **EngageSDK 漏洞组件与机制摘要（Microsoft 2026-04-09 公告 / Oversecured 2026-06-01 复盘）**：
  * **脆弱入口**：`EngageLab EngageSDK`（`< 5.2.1`）中的导出 Activity **`MTCommonActivity`**。
  * **成因与危害**：未对入站 Intent 校验发送方来源，外部同机恶意应用可借 Intent 重定向获取宿主私有 `ContentProvider` 权限，进而暴露宿主加密钱包及商业 App 的私有存储、认证令牌与钱包凭据。
* **报告列举的同类供应链 SDK 导出组件与 URI 覆写漏洞 PoC 代码（`canhub` Image Cropper SDK，发现于某大型加密货币应用）**：
  * 攻击者构造指向宿主私有目录 `shared_prefs/SecureStore.xml` 的 `file://` URI 作为 `customOutputUri` 参数投递至导出的 `com.canhub.cropper.CropImageActivity`：
  ```java
  Bundle extras = new Bundle();
  Uri.Builder builder = new Uri.Builder();
  builder.scheme("file");
  builder.authority("");
  builder.path("/data/user/0/com.example/cache/DocumentPicker/646fe846-40dd-47a0-9683-c5f799970d1f.jpeg");
  Uri uri = builder.build();
  extras.putParcelable("CROP_IMAGE_EXTRA_SOURCE", uri);
  builder.path("/data/user/0/com.example/shared_prefs/SecureStore.xml");
  Uri uri2 = builder.build();
  CropImageOptions opt = new CropImageOptions();
  if (uri2 != null) {
      opt.customOutputUri = uri2;
  }
  extras.putParcelable("CROP_IMAGE_EXTRA_OPTIONS", opt);
  Intent intent = new Intent();
  intent.putExtra("CROP_IMAGE_EXTRA_BUNDLE", extras);
  intent.setClassName("com.example", "com.canhub.cropper.CropImageActivity");
  mStartForResult.launch(intent);
  ```
  * 底层 Sink 函数 `BitmapUtils.writeBitmapToUri`（Kotlin）未校验目标路径是否位于 SDK 工作目录外、未校验证书/扩展名与 `compressFormat` 一致性，直接以 `WRITE_AND_TRUNCATE` 模式覆写宿主私有存储文件：
  ```kotlin
  fun writeBitmapToUri(
      context: Context,
      bitmap: Bitmap,
      compressFormat: CompressFormat,
      compressQuality: Int,
      customOutputUri: Uri?,
  ): Uri {
      val newUri = customOutputUri ?: buildUri(context, compressFormat)
      return context.contentResolver.openOutputStream(newUri, WRITE_AND_TRUNCATE).use {
          bitmap.compress(compressFormat, compressQuality, it)
          newUri
      }
  }
  ```
* **检测方法论对比（Oversecured 实证）**：
  * 纯源码 SAST 无法检出以 `.aar` / `.jar` / `.framework` / `.xcframework` 分发的第三方 SDK 内部缺陷；模式匹配工具（如 MobSF）缺乏完整跨组件污点数据流追踪，易产生漏报或极高误报。
  * 需直接对最终交付的编译产物（`.apk` / `.apks` / `.aab`）进行反编译与跨第一方/第三方边界的数据流与污点分析（即使经过 ProGuard / R8 混淆），追踪来自 Deep Link、Intent、QR Code、IPC、本地网络与 SMS 等外部污点源是否可达敏感 Sink，并结合 DAST 在运行时核验实际网络外联与 OS 交互行为；合规层面对应 OWASP `MASVS-CODE-3` / `MASVS-CODE-5` 与 `PCI DSS 4.0.1` 对第三方 SDK 的持续资产盘点（SBOM）与漏洞治理要求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Oversecured (2026-06-01) — SDK Security in Mobile Apps: EngageSDK Intent Redirection Across 50M Installs](https://oversecured.com/blog/blog-sdk-security-mobile-apps)
