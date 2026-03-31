export interface UserPublic { id: string; username: string; first_name: string; last_name: string; bio: string | null; avatar_url: string | null; cover_url: string | null; is_private: boolean; is_verified: boolean; created_at: string; }
export interface UserPrivate extends UserPublic { email: string; locale: string; show_email: boolean; show_online: boolean; totp_enabled: boolean; is_admin: boolean; is_moderator: boolean; last_login: string | null; updated_at: string; }
export interface TokenPair { access_token: string; refresh_token: string; token_type: string; }
export interface Post { id: string; author: UserPublic; content: string | null; visibility: "public" | "friends" | "private"; repost_of_id: string | null; group_id: string | null; like_count: number; comment_count: number; repost_count: number; is_pinned: boolean; media: MediaItem[]; created_at: string; updated_at: string; }
export interface MediaItem { id: string; media_type: string; stored_path: string; thumbnail_path: string | null; mime_type: string; width: number | null; height: number | null; }
export interface Comment { id: string; post_id: string; author: UserPublic; parent_id: string | null; content: string; created_at: string; }
export interface PaginatedPosts { items: Post[]; total: number; page: number; per_page: number; }
export interface Chat { id: string; is_group: boolean; name: string | null; avatar_url: string | null; members: ChatMember[]; last_message: Message | null; created_at: string; }
export interface ChatMember { user: UserPublic; is_admin: boolean; joined_at: string; }
export interface Message { id: string; chat_id: string; sender: UserPublic; content: string | null; media_url: string | null; is_edited: boolean; is_deleted: boolean; created_at: string; updated_at: string; }
export interface Group { id: string; name: string; slug: string; description: string | null; avatar_url: string | null; cover_url: string | null; group_type: "public" | "private" | "closed"; owner: UserPublic; member_count: number; created_at: string; }
export interface PlatformStats { total_users: number; active_users_today: number; active_users_month: number; total_posts: number; total_groups: number; total_messages: number; pending_moderation: number; }
