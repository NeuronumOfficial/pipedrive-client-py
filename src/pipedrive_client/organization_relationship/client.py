import httpx

from pipedrive_client.base_client import PipedriveResourceClient
from pipedrive_client.decorators import apiendpoint
from pipedrive_client.organization_relationship import responses as r
from pipedrive_client.organization_relationship import schemas as s


class PipedriveOrganizationRelationshipClient(PipedriveResourceClient):
    @apiendpoint(url="/api/v1/organizationRelationships", method="GET")
    def get_organization_relationships(
        self, request: httpx.Request, /, query: s.GetOrganizationRelationshipsQuery
    ) -> r.GetOrganizationRelationshipsResponse:
        return self._send(request, r.GetOrganizationRelationshipsResponse, query=query)

    @apiendpoint(url="/api/v1/organizationRelationships", method="POST")
    def add_organization_relationship(
        self, request: httpx.Request, /, data: s.AddOrganizationRelationshipRequest
    ) -> r.AddOrganizationRelationshipResponse:
        return self._send(request, r.AddOrganizationRelationshipResponse, body=data)

    @apiendpoint(url="/api/v1/organizationRelationships/{id}", method="DELETE")
    def delete_organization_relationship(
        self, request: httpx.Request, /, id: int
    ) -> r.DeleteOrganizationRelationshipResponse:
        return self._send(request, r.DeleteOrganizationRelationshipResponse)

    @apiendpoint(url="/api/v1/organizationRelationships/{id}", method="GET")
    def get_organization_relationship(
        self,
        request: httpx.Request,
        /,
        id: int,
        *,
        query: s.GetOrganizationRelationshipQuery | None = None,
    ) -> r.GetOrganizationRelationshipResponse:
        return self._send(request, r.GetOrganizationRelationshipResponse, query=query)

    @apiendpoint(url="/api/v1/organizationRelationships/{id}", method="PUT")
    def update_organization_relationship(
        self,
        request: httpx.Request,
        /,
        id: int,
        data: s.UpdateOrganizationRelationshipRequest | None = None,
    ) -> r.UpdateOrganizationRelationshipResponse:
        return self._send(request, r.UpdateOrganizationRelationshipResponse, body=data)
