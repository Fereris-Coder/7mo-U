plugins {
    alias(libs.plugins.android.application)
}

layout.buildDirectory.set(file("C:/Users/renat/AppData/Local/Temp/AgendaBuild/app"))

android {
    namespace = "com.example.agenda"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.example.agenda"
        minSdk = 24
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_11
        targetCompatibility = JavaVersion.VERSION_11
    }
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.appcompat)
    implementation(libs.material)
    implementation(libs.androidx.activity)
    implementation("com.android.volley:volley:1.2.1")
    implementation("androidx.recyclerview:recyclerview:1.3.2")
    implementation("androidx.cardview:cardview:1.0.0")
}
