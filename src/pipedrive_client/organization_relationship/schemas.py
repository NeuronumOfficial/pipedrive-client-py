from typing import Literal

import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipsQuery(ModelBase):
    org_id: int


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationRelationshipRequest(ModelBase):
    type: Literal["parent", "related"]
    rel_owner_org_id: int
    rel_linked_org_id: int
    org_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipQuery(ModelBase):
    org_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class UpdateOrganizationRelationshipRequest(ModelBase):
    org_id: int | None = None
    type: Literal["parent", "related"] | None = None
    rel_owner_org_id: int | None = None
    rel_linked_org_id: int | None = None
