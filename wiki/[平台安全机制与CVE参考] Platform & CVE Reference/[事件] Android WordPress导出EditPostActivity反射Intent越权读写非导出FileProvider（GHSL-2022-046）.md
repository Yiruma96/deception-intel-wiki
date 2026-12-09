# [事件] Android WordPress导出EditPostActivity反射Intent越权读写非导出FileProvider（GHSL-2022-046）

* **攻击类型**：高危权限诱导 · Android 导出组件 Intent 反射与非导出 ContentProvider 代理越权读写
* **活跃时间与地区**：2022-07-01 通过 HackerOne 报告，同日维护者确认接收；2022-07-04 维护者确认漏洞并在 WordPress for Android `20.1.1` 发布修复 · 全球受影响版本（测试版本 `20.1`）用户设备；原文未披露在野发案数或涉案金额
* **涉事软件与样本**：受影响应用为 `WordPress for Android`（`< 20.1.1`，测试版本 `20.1`）；示例涉及包名 `org.wordpress.android.prealpha`、导出组件 `org.wordpress.android.ui.posts.EditPostActivity`、非导出提供者 `androidx.core.content.FileProvider`（`authorities="${applicationId}.provider"`，路径配置映射 `<external-path name="external_files" path="." />`）及依赖组件 `org.wordpress:fluxc`（`SiteModel`）；漏洞编号 `GHSL-2022-046`；修复 PR 为 `wordpress-mobile/WordPress-Android#16857` 与热修复 `#16858`；原文未披露在野恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同设备零权限恶意应用落地

* **行为序列与强迫交互**：
  1. 恶意应用安装于已部署 WordPress for Android（`< 20.1.1`）的同一台 Android 终端上，无需申请外置存储读写等特殊权限（no special permissions）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：构造含 URI 授权标志的 Intent 并拉起导出 Activity

* **行为序列与强迫交互**：
  1. 恶意应用构造显式指向 `org.wordpress.android.ui.posts.EditPostActivity` 的 `Intent`，并附加 `FLAG_GRANT_READ_URI_PERMISSION` 与/或 `FLAG_GRANT_WRITE_URI_PERMISSION` 标志。
  2. 将 `Intent` 的 `data` 设为 WordPress 非导出 `FileProvider` 下对应外置存储文件的 URI（例如 `content://org.wordpress.android.prealpha.provider/external_files/...`），同时写入避免编辑器空指针崩溃所需的 extra 参数（如 `SiteModel` 类型的 `SITE` 与 `isLandingEditor`），通过 `startActivityForResult` 唤起 `EditPostActivity`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：页面退出触发 Intent 原样反射

* **行为序列与强迫交互**：
  1. 当用户退出突然打开的 `EditPostActivity`（或编辑流程进入 `SAVED_ONLINE`、`SAVED_LOCALLY`、`CANCELLED` 状态）时，`mViewModel.getOnFinish()` 回调触发 `saveResult()` 方法并随后调用 `finish()`。
  2. `saveResult()` 直接调用 `getIntent()` 获取外部传入的原始 `Intent`，在附加编辑状态字段后通过 `setResult(RESULT_OK, i)` 将该 `Intent` 原样反射返回给调用方应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：免授权代理读写设备外置存储

* **行为序列与强迫交互**：
  1. 由于 WordPress 在清单中将 `FileProvider` 配置为 `android:exported="false"` 且 `android:grantUriPermissions="true"`，且 `provider_paths` 将 `<external-path name="external_files" path="." />` 映射到外置存储根目录，反射回的 `Intent` 使调用方在 `onActivityResult` 中自动获授对该非导出 `FileProvider` 目标 URI 的读写权限。
  2. 恶意应用无需自身申请存储权限，即可通过 `contentResolver` 以 WordPress for Android 为代理读取或写入设备外置存储中的文件，形成本地权限提升。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **受影响导出 Activity 声明（`AndroidManifest.xml:242`）**：
```xml
<activity
    android:name=".ui.posts.EditPostActivity"
    android:theme="@style/WordPress.NoActionBar"
    android:windowSoftInputMode="stateHidden|adjustResize"
    android:exported="true">
    <meta-data
        android:name="android.support.PARENT_ACTIVITY"
        android:value=".ui.posts.PostsListActivity" />
    <intent-filter>
        <action android:name="android.intent.action.MAIN" />
    </intent-filter>
</activity>
```

* **触发 Intent 原样反射的核心方法（`EditPostActivity.java:2011` 与 `891`）**：
```java
private void saveResult(boolean saved, boolean uploadNotStarted) {
    Intent i = getIntent();
    i.putExtra(EXTRA_UPLOAD_NOT_STARTED, uploadNotStarted);
    i.putExtra(EXTRA_HAS_FAILED_MEDIA, hasFailedMedia());
    i.putExtra(EXTRA_IS_PAGE, mIsPage);
    i.putExtra(EXTRA_IS_LANDING_EDITOR, mIsLandingEditor);
    i.putExtra(EXTRA_HAS_CHANGES, saved);
    i.putExtra(EXTRA_POST_LOCAL_ID, mEditPostRepository.getId());
    i.putExtra(EXTRA_POST_REMOTE_ID, mEditPostRepository.getRemotePostId());
    i.putExtra(EXTRA_RESTART_EDITOR, mRestartEditorOption.name());
    i.putExtra(STATE_KEY_EDITOR_SESSION_DATA, mPostEditorAnalyticsSession);
    i.putExtra(EXTRA_IS_NEW_POST, mIsNewPost);
    setResult(RESULT_OK, i);
}
```
```java
mViewModel.getOnFinish().observe(this, finishEvent ->
    finishEvent.applyIfNotHandled(activityFinishState -> {
        switch (activityFinishState) {
            case SAVED_ONLINE:
                saveResult(true, false);
                break;
            case SAVED_LOCALLY:
                saveResult(true, true);
                break;
            case CANCELLED:
                saveResult(false, true);
                break;
        }
        removePostOpenInEditorStickyEvent();
        mEditorMedia.definitelyDeleteBackspaceDeletedMediaItemsAsync();
        finish();
        return null;
    }));
```

* **非导出 `FileProvider` 与全外置存储路径暴露配置（`AndroidManifest.xml:1024` 与 `provider_paths`）**：
```xml
<provider
    android:name="androidx.core.content.FileProvider"
    android:authorities="${applicationId}.provider"
    android:exported="false"
    android:grantUriPermissions="true">
    <meta-data
        android:name="android.support.FILE_PROVIDER_PATHS"
        android:resource="@xml/provider_paths" />
</provider>
```
```xml
<?xml version="1.0" encoding="utf-8"?>
<paths xmlns:android="http://schemas.android.com/apk/res/android">
    <external-path name="external_files" path="." />
</paths>
```

* **攻击利用流程抽象与官方修复**：调用方仅需通过 `startActivityForResult` 向 `EditPostActivity` 传递携带 `FLAG_GRANT_READ_URI_PERMISSION` / `FLAG_GRANT_WRITE_URI_PERMISSION` 与目标 `FileProvider` URI 的 `Intent`，在 `onActivityResult` 回调中即可通过 `contentResolver` 访问对应外置存储文件。官方已通过 PR `#16857` 与 `#16858` 修复此问题。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [GitHub Security Lab GHSL-2022-046 — Arbitrary Intent in WordPress for Android Leads to Read and Write Access](https://securitylab.github.com/advisories/GHSL-2022-046_WordPress_for_Android)
