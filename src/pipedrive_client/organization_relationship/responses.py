import attr

from pipedrive_client.base_schema import ModelBase


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelationshipOrganizationInfoItem(ModelBase):
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    cc_email: str | None = None
    value: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationRelationshipDetails(ModelBase):
    id: int | None = None
    type: str | None = None
    rel_owner_org_id: RelationshipOrganizationInfoItem | None = None
    rel_linked_org_id: RelationshipOrganizationInfoItem | None = None
    add_time: str | None = None
    update_time: str | None = None
    active_flag: str | None = None
    calculated_type: str | None = None
    calculated_related_org_id: int | None = None
    related_organization_name: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipsResponseAdditionalData(ModelBase):
    start: int | None = None
    limit: int | None = None
    more_items_in_collection: bool | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationDataWithId(ModelBase):
    id: int | None = None
    name: str | None = None
    people_count: int | None = None
    owner_id: int | None = None
    address: str | None = None
    cc_email: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class RelatedOrganizationData(ModelBase):
    ORGANIZATION_ID: OrganizationDataWithId | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipsResponseRelatedObjects(ModelBase):
    organization: dict[str, OrganizationDataWithId] | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipsResponse(ModelBase):
    success: bool | None = None
    data: tuple[OrganizationRelationshipDetails, ...] | None = None
    additional_data: GetOrganizationRelationshipsResponseAdditionalData | None = None
    related_objects: GetOrganizationRelationshipsResponseRelatedObjects | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationRelationshipResponseData(ModelBase):
    id: int | None = None
    type: str | None = None
    rel_owner_org_id: RelationshipOrganizationInfoItem | None = None
    rel_linked_org_id: RelationshipOrganizationInfoItem | None = None
    add_time: str | None = None
    update_time: str | None = None
    active_flag: str | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class AddOrganizationRelationshipResponse(ModelBase):
    success: bool | None = None
    data: AddOrganizationRelationshipResponseData | None = None
    related_objects: GetOrganizationRelationshipsResponseRelatedObjects | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationRelationshipResponseData(ModelBase):
    id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class DeleteOrganizationRelationshipResponse(ModelBase):
    success: bool | None = None
    data: DeleteOrganizationRelationshipResponseData | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class OrganizationRelationshipWithCalculatedFields(ModelBase):
    id: int | None = None
    type: str | None = None
    rel_owner_org_id: RelationshipOrganizationInfoItem | None = None
    rel_linked_org_id: RelationshipOrganizationInfoItem | None = None
    add_time: str | None = None
    update_time: str | None = None
    active_flag: str | None = None
    calculated_type: str | None = None
    calculated_related_org_id: int | None = None


@attr.define(auto_attribs=True, frozen=True, kw_only=True)
class GetOrganizationRelationshipResponse(ModelBase):
    success: bool | None = None
    data: OrganizationRelationshipWithCalculatedFields | None = None
    related_objects: GetOrganizationRelationshipsResponseRelatedObjects | None = None


UpdateOrganizationRelationshipResponse = AddOrganizationRelationshipResponse
