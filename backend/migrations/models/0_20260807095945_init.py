from tortoise import BaseDBAsyncClient

RUN_IN_TRANSACTION = True


async def upgrade(db: BaseDBAsyncClient) -> str:
    return """
        CREATE TABLE IF NOT EXISTS "api" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "path" VARCHAR(100) NOT NULL /* API路径 */,
    "method" VARCHAR(6) NOT NULL /* 请求方法 */,
    "summary" VARCHAR(500) NOT NULL /* 请求简介 */,
    "tags" VARCHAR(100) NOT NULL /* API标签 */
);
CREATE INDEX IF NOT EXISTS "idx_api_created_78d19f" ON "api" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_api_updated_643c8b" ON "api" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_api_path_9ed611" ON "api" ("path");
CREATE INDEX IF NOT EXISTS "idx_api_method_a46dfb" ON "api" ("method");
CREATE INDEX IF NOT EXISTS "idx_api_summary_400f73" ON "api" ("summary");
CREATE INDEX IF NOT EXISTS "idx_api_tags_04ae27" ON "api" ("tags");
CREATE TABLE IF NOT EXISTS "auditlog" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "user_id" INT NOT NULL /* 用户ID */,
    "username" VARCHAR(64) NOT NULL /* 用户名称 */,
    "module" VARCHAR(64) NOT NULL /* 功能模块 */,
    "summary" VARCHAR(128) NOT NULL /* 请求描述 */,
    "method" VARCHAR(10) NOT NULL /* 请求方法 */,
    "path" VARCHAR(255) NOT NULL /* 请求路径 */,
    "status" INT NOT NULL /* 状态码 */,
    "response_time" INT NOT NULL /* 响应时间(单位ms) */,
    "request_args" JSON /* 请求参数 */,
    "response_body" JSON /* 返回数据 */
);
CREATE INDEX IF NOT EXISTS "idx_auditlog_created_cc33d0" ON "auditlog" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_auditlog_updated_2f871f" ON "auditlog" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_auditlog_user_id_4b93fa" ON "auditlog" ("user_id");
CREATE INDEX IF NOT EXISTS "idx_auditlog_usernam_b187b3" ON "auditlog" ("username");
CREATE INDEX IF NOT EXISTS "idx_auditlog_module_04058b" ON "auditlog" ("module");
CREATE INDEX IF NOT EXISTS "idx_auditlog_summary_3e27da" ON "auditlog" ("summary");
CREATE INDEX IF NOT EXISTS "idx_auditlog_method_4270a2" ON "auditlog" ("method");
CREATE INDEX IF NOT EXISTS "idx_auditlog_path_b99502" ON "auditlog" ("path");
CREATE INDEX IF NOT EXISTS "idx_auditlog_status_2a72d2" ON "auditlog" ("status");
CREATE INDEX IF NOT EXISTS "idx_auditlog_respons_8caa87" ON "auditlog" ("response_time");
CREATE TABLE IF NOT EXISTS "dept" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "name" VARCHAR(20) NOT NULL UNIQUE /* 部门名称 */,
    "desc" VARCHAR(500) /* 备注 */,
    "is_deleted" INT NOT NULL /* 软删除标记 */,
    "order" INT NOT NULL /* 排序 */,
    "parent_id" INT NOT NULL /* 父部门ID */
);
CREATE INDEX IF NOT EXISTS "idx_dept_created_4b11cf" ON "dept" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_dept_updated_0c0bd1" ON "dept" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_dept_name_c2b9da" ON "dept" ("name");
CREATE INDEX IF NOT EXISTS "idx_dept_is_dele_466228" ON "dept" ("is_deleted");
CREATE INDEX IF NOT EXISTS "idx_dept_order_ddabe1" ON "dept" ("order");
CREATE INDEX IF NOT EXISTS "idx_dept_parent__a71a57" ON "dept" ("parent_id");
CREATE TABLE IF NOT EXISTS "deptclosure" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "ancestor" INT NOT NULL /* 父代 */,
    "descendant" INT NOT NULL /* 子代 */,
    "level" INT NOT NULL /* 深度 */
);
CREATE INDEX IF NOT EXISTS "idx_deptclosure_created_96f6ef" ON "deptclosure" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_deptclosure_updated_41fc08" ON "deptclosure" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_deptclosure_ancesto_fbc4ce" ON "deptclosure" ("ancestor");
CREATE INDEX IF NOT EXISTS "idx_deptclosure_descend_2ae8b1" ON "deptclosure" ("descendant");
CREATE INDEX IF NOT EXISTS "idx_deptclosure_level_ae16b2" ON "deptclosure" ("level");
CREATE TABLE IF NOT EXISTS "menu" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "name" VARCHAR(20) NOT NULL /* 菜单名称 */,
    "remark" JSON /* 保留字段 */,
    "menu_type" VARCHAR(7) /* 菜单类型 */,
    "icon" VARCHAR(100) /* 菜单图标 */,
    "path" VARCHAR(100) NOT NULL /* 菜单路径 */,
    "order" INT NOT NULL /* 排序 */,
    "parent_id" INT NOT NULL /* 父菜单ID */,
    "is_hidden" INT NOT NULL /* 是否隐藏 */,
    "component" VARCHAR(100) NOT NULL /* 组件 */,
    "keepalive" INT NOT NULL /* 存活 */,
    "redirect" VARCHAR(100) /* 重定向 */
);
CREATE INDEX IF NOT EXISTS "idx_menu_created_b6922b" ON "menu" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_menu_updated_e6b0a1" ON "menu" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_menu_name_b9b853" ON "menu" ("name");
CREATE INDEX IF NOT EXISTS "idx_menu_path_bf95b2" ON "menu" ("path");
CREATE INDEX IF NOT EXISTS "idx_menu_order_606068" ON "menu" ("order");
CREATE INDEX IF NOT EXISTS "idx_menu_parent__bebd15" ON "menu" ("parent_id");
CREATE TABLE IF NOT EXISTS "role" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "name" VARCHAR(20) NOT NULL UNIQUE /* 角色名称 */,
    "desc" VARCHAR(500) /* 角色描述 */
);
CREATE INDEX IF NOT EXISTS "idx_role_created_7f5f71" ON "role" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_role_updated_5dd337" ON "role" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_role_name_e5618b" ON "role" ("name");
CREATE TABLE IF NOT EXISTS "user" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "created_at" TIMESTAMP NOT NULL,
    "updated_at" TIMESTAMP NOT NULL,
    "username" VARCHAR(20) NOT NULL UNIQUE /* 用户名称 */,
    "alias" VARCHAR(30) /* 姓名 */,
    "email" VARCHAR(255) NOT NULL UNIQUE /* 邮箱 */,
    "phone" VARCHAR(20) /* 电话 */,
    "password" VARCHAR(128) /* 密码 */,
    "is_active" INT NOT NULL /* 是否激活 */,
    "is_superuser" INT NOT NULL /* 是否为超级管理员 */,
    "last_login" TIMESTAMP /* 最后登录时间 */,
    "dept_id" INT /* 部门ID */
);
CREATE INDEX IF NOT EXISTS "idx_user_created_b19d59" ON "user" ("created_at");
CREATE INDEX IF NOT EXISTS "idx_user_updated_dfdb43" ON "user" ("updated_at");
CREATE INDEX IF NOT EXISTS "idx_user_usernam_9987ab" ON "user" ("username");
CREATE INDEX IF NOT EXISTS "idx_user_alias_6f9868" ON "user" ("alias");
CREATE INDEX IF NOT EXISTS "idx_user_email_1b4f1c" ON "user" ("email");
CREATE INDEX IF NOT EXISTS "idx_user_phone_4e3ecc" ON "user" ("phone");
CREATE INDEX IF NOT EXISTS "idx_user_is_acti_83722a" ON "user" ("is_active");
CREATE INDEX IF NOT EXISTS "idx_user_is_supe_b8a218" ON "user" ("is_superuser");
CREATE INDEX IF NOT EXISTS "idx_user_last_lo_af118a" ON "user" ("last_login");
CREATE INDEX IF NOT EXISTS "idx_user_dept_id_d4490b" ON "user" ("dept_id");
CREATE TABLE IF NOT EXISTS "aerich" (
    "id" INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    "version" VARCHAR(255) NOT NULL,
    "app" VARCHAR(100) NOT NULL,
    "content" JSON NOT NULL
);
CREATE TABLE IF NOT EXISTS "role_menu" (
    "role_id" BIGINT NOT NULL REFERENCES "role" ("id") ON DELETE CASCADE,
    "menu_id" BIGINT NOT NULL REFERENCES "menu" ("id") ON DELETE CASCADE
);
CREATE UNIQUE INDEX IF NOT EXISTS "uidx_role_menu_role_id_90801c" ON "role_menu" ("role_id", "menu_id");
CREATE TABLE IF NOT EXISTS "role_api" (
    "role_id" BIGINT NOT NULL REFERENCES "role" ("id") ON DELETE CASCADE,
    "api_id" BIGINT NOT NULL REFERENCES "api" ("id") ON DELETE CASCADE
);
CREATE UNIQUE INDEX IF NOT EXISTS "uidx_role_api_role_id_ba4286" ON "role_api" ("role_id", "api_id");
CREATE TABLE IF NOT EXISTS "user_role" (
    "user_id" BIGINT NOT NULL REFERENCES "user" ("id") ON DELETE CASCADE,
    "role_id" BIGINT NOT NULL REFERENCES "role" ("id") ON DELETE CASCADE
);
CREATE UNIQUE INDEX IF NOT EXISTS "uidx_user_role_user_id_d0bad3" ON "user_role" ("user_id", "role_id");"""


async def downgrade(db: BaseDBAsyncClient) -> str:
    return """
        """


MODELS_STATE = (
    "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"
)
