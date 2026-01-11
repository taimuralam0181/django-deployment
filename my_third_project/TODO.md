# TODO List for Django Project Fixes

## 1. Fix settings.py ✅

- Change MEDIA_ROOT to 'Media' (uppercase to match folder) ✅
- Change STATIC_DIRS to STATICFILES_DIRS ✅

## 2. Rewrite login_app/views.py ✅

- Add error handling in index view for missing UserInfo ✅
- Fix register view to redirect after success ✅
- Fix user_login to render login template with error on failure ✅
- Fix user_logout to redirect to index ✅
- Ensure clean, beginner-friendly code ✅

## 3. Rewrite login_app/urls.py ✅

- Standardize URL patterns for better structure ✅

## 4. Rewrite my_third_project/urls.py ✅

- Ensure media serving is correct ✅

## 5. Rewrite templates/login_app/index.html ✅

- Fix duplicate img tags and correct src path for profile pic ✅
- Clean up template logic ✅

## 6. Rewrite templates/login_app/login.html ✅

- Add error message display ✅

## 7. Rewrite templates/login_app/register.html ✅

- Ensure proper form rendering and success message ✅

## 8. Fix templates/login_app/base.html ✅

- Fix malformed HTML in navbar ✅
- Fix title syntax ✅

## 9. Test and verify all fixes

- Run server and check functionality
