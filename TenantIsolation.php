<?php
namespace App\Http\Middleware;
use Closure; use Illuminate\Http\Request;
// Every accounting query MUST be scoped by the authenticated user's tenant_id.
// Never trust a tenant_id sent by the client.
class TenantIsolation {
  public function handle(Request $request, Closure $next) {
    abort_unless($request->user() && $request->user()->tenant_id, 403);
    app()->instance('tenant_id', $request->user()->tenant_id);
    return $next($request);
  }
}
